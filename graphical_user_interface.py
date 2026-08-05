import tkinter as tk
import tkinter.font as tkFont
from tkinter import scrolledtext
from tkinter import simpledialog, messagebox
import sys
import contextlib
from io import StringIO
from library import Library


class LibraryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("900x600")

        self.library = Library()

        self.left_frame = tk.Frame(root)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        self.button_canvas = tk.Canvas(self.left_frame, width=220, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(
            self.left_frame,
            orient="vertical",
            command=self.button_canvas.yview,
            bg="#b0b0b0",
            activebackground="#808080",
            troughcolor="#e6e6e6",
            width=16
        )

        self.button_canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.button_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.button_frame = tk.Frame(self.button_canvas)

        self.button_canvas.create_window(
            (0, 0),
            window=self.button_frame,
            anchor="nw"
        )

        self.button_frame.bind(
            "<Configure>",
            lambda e: self.button_canvas.configure(
                scrollregion=self.button_canvas.bbox("all")
            )
        )

        self.button_canvas.bind(
            "<Configure>",
            lambda e: self.button_canvas.itemconfig(
                1,
                width=e.width
            )
        )

        self.output_frame = tk.Frame(root)
        self.output_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        bold_font = tkFont.Font(family="Courier", size=10, weight="bold")
        self.output_text = scrolledtext.ScrolledText(
            self.output_frame,
            wrap=tk.WORD,
            font=bold_font
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)

        self.create_buttons()

    def create_buttons(self):
        buttons = [
            ("List Books", self.list_books),
            ("Add Book", self.add_book),
            ("Remove Book", self.remove_book),
            ("Update Book", self.update_book),
            ("Search Books", self.search_books),
            ("Sort Books", self.sort_books),
            ("Borrow Book", self.borrow_book),
            ("Return Book", self.return_book),
            ("List Members", self.list_members),
            ("Add Member", self.add_member),
            ("Remove Member", self.remove_member),
            ("Update Member", self.update_member),
            ("Search Members", self.search_members),
            ("Sort Members", self.sort_members),
            ("Save Data", self.save_data),
            ("Exit", self.exit_app)
        ]

        for text, command in buttons:
            btn = tk.Button(self.button_frame, text=text, command=command, width=20, anchor="w")
            btn.pack(pady=5, fill=tk.X)

    def display_output(self, content):
        self.output_text.config(state='normal')
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, content)
        self.output_text.config(state='disabled')

    def capture_print(self, func, *args, **kwargs):
        with contextlib.redirect_stdout(StringIO()) as output:
            func(*args, **kwargs)
            captured = output.getvalue()
        self.display_output(captured)

    def list_books(self):
        self.capture_print(self.library.list_books)

    def add_book(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Book")
        dialog.geometry("300x250")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="ISBN:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        isbn_entry = tk.Entry(dialog)
        isbn_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(dialog, text="Title:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        title_entry = tk.Entry(dialog)
        title_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(dialog, text="Author:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        author_entry = tk.Entry(dialog)
        author_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(dialog, text="Publication Date:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        pub_entry = tk.Entry(dialog)
        pub_entry.grid(row=3, column=1, padx=5, pady=5)

        result = {"success": False}

        def on_ok():
            isbn = isbn_entry.get()
            title = title_entry.get()
            author = author_entry.get()
            pub = pub_entry.get()
            try:
                with contextlib.redirect_stdout(StringIO()) as output:
                    self.library.add_book(isbn, title, author, pub)
                    msg = output.getvalue()
                if "already exists" in msg or "Error" in msg:
                    messagebox.showerror("Error", msg)
                else:
                    messagebox.showinfo("Success", "Book added successfully!")
                    self.display_output(msg)
                dialog.destroy()
            except ValueError as e:
                messagebox.showerror("Invalid Input", str(e))

        def on_cancel():
            dialog.destroy()

        btn_ok = tk.Button(dialog, text="Add", command=on_ok)
        btn_ok.grid(row=4, column=0, padx=5, pady=10)
        btn_cancel = tk.Button(dialog, text="Cancel", command=on_cancel)
        btn_cancel.grid(row=4, column=1, padx=5, pady=10)

        dialog.wait_window()

    def remove_book(self):
        isbn = simpledialog.askstring("Remove Book", "Enter ISBN of book to remove:")
        if isbn is None:
            return
        if not isbn.strip():
            messagebox.showerror("Error", "ISBN cannot be empty.")
            return
        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.remove_book(isbn)
            msg = output.getvalue()
        self.display_output(msg)

    def update_book(self):
        isbn = simpledialog.askstring("Update Book", "Enter ISBN of book to update:")
        if isbn is None:
            return
        if not isbn.strip():
            messagebox.showerror("Error", "ISBN cannot be empty.")
            return

        field = simpledialog.askstring("Update Book", "Which field to update? (title, author, publication_date):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["title", "author", "publication_date"]:
            messagebox.showerror("Error", "Invalid field. Must be 'title', 'author', or 'publication_date'.")
            return

        new_value = simpledialog.askstring("Update Book", f"Enter new {field}:")
        if new_value is None:
            return
        if field in ["title", "author"] and not new_value.strip():
            messagebox.showerror("Error", f"{field.capitalize()} cannot be empty.")
            return

        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.update_book(isbn, field, new_value)
            msg = output.getvalue()
        self.display_output(msg)

    def search_books(self):
        field = simpledialog.askstring("Search Books", "Search by? (title, author, isbn):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["title", "author", "isbn"]:
            messagebox.showerror("Error", "Invalid field.")
            return

        query = simpledialog.askstring("Search Books", f"Enter {field}:")
        if query is None:
            return
        if not query.strip():
            messagebox.showerror("Error", "Query cannot be empty.")
            return

        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.search_books(field, query)
            msg = output.getvalue()
        self.display_output(msg)

    def sort_books(self):
        field = simpledialog.askstring("Sort Books", "Sort by? (title, author, publication_date):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["title", "author", "publication_date"]:
            messagebox.showerror("Error", "Invalid field.")
            return

        reverse = messagebox.askyesno("Sort Order", "Sort in descending order?")

        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.sort_books(field, reverse)
            msg = output.getvalue()
        self.display_output(msg)

    def borrow_book(self):
        isbn = simpledialog.askstring("Borrow Book", "Enter ISBN of the book to borrow:")
        if isbn is None:
            return
        if not isbn.strip():
            messagebox.showerror("Error", "ISBN cannot be empty.")
            return

        member_id = simpledialog.askstring("Borrow Book", "Enter your Member ID:")
        if member_id is None:
            return
        if not member_id.strip():
            messagebox.showerror("Error", "Member ID cannot be empty.")
            return

        result = self.library.borrow_book(isbn, member_id)
        self.display_output(result)

    def return_book(self):
        isbn = simpledialog.askstring("Return Book", "Enter ISBN of the book to return:")
        if isbn is None:
            return
        if not isbn.strip():
            messagebox.showerror("Error", "ISBN cannot be empty.")
            return

        member_id = simpledialog.askstring("Return Book", "Enter your Member ID:")
        if member_id is None:
            return
        if not member_id.strip():
            messagebox.showerror("Error", "Member ID cannot be empty.")
            return

        result = self.library.return_book(isbn, member_id)
        self.display_output(result)

    def list_members(self):
        self.capture_print(self.library.list_members)

    def add_member(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Member")
        dialog.geometry("300x200")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Member ID:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        id_entry = tk.Entry(dialog)
        id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(dialog, text="Name:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        name_entry = tk.Entry(dialog)
        name_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(dialog, text="Email:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        email_entry = tk.Entry(dialog)
        email_entry.grid(row=2, column=1, padx=5, pady=5)

        def on_ok():
            mid = id_entry.get()
            name = name_entry.get()
            email = email_entry.get()
            try:
                with contextlib.redirect_stdout(StringIO()) as output:
                    self.library.add_member(mid, name, email)
                    msg = output.getvalue()
                if "already exists" in msg:
                    messagebox.showerror("Error", msg)
                else:
                    messagebox.showinfo("Success", "Member added successfully!")
                    self.display_output(msg)
                dialog.destroy()
            except ValueError as e:
                messagebox.showerror("Invalid Input", str(e))

        def on_cancel():
            dialog.destroy()

        tk.Button(dialog, text="Add", command=on_ok).grid(row=3, column=0, padx=5, pady=10)
        tk.Button(dialog, text="Cancel", command=on_cancel).grid(row=3, column=1, padx=5, pady=10)
        dialog.wait_window()

    def remove_member(self):
        mid = simpledialog.askstring("Remove Member", "Enter Member ID to remove:")
        if mid is None:
            return
        if not mid.strip():
            messagebox.showerror("Error", "Member ID cannot be empty.")
            return
        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.remove_member(mid)
            msg = output.getvalue()
        self.display_output(msg)

    def update_member(self):
        mid = simpledialog.askstring("Update Member", "Enter Member ID to update:")
        if mid is None:
            return
        if not mid.strip():
            messagebox.showerror("Error", "Member ID cannot be empty.")
            return

        field = simpledialog.askstring("Update Member", "Which field to update? (name, email):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["name", "email"]:
            messagebox.showerror("Error", "Invalid field. Must be 'name' or 'email'.")
            return

        new_value = simpledialog.askstring("Update Member", f"Enter new {field}:")
        if new_value is None:
            return
        if field == "name" and not new_value.strip():
            messagebox.showerror("Error", "Name cannot be empty.")
            return

        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.update_member(mid, field, new_value)
            msg = output.getvalue()
        self.display_output(msg)

    def search_members(self):
        field = simpledialog.askstring("Search Members", "Search by? (name, id):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["name", "id"]:
            messagebox.showerror("Error", "Invalid field.")
            return
        if field == "id":
            field = "member_id"

        query = simpledialog.askstring("Search Members", f"Enter {field}:")
        if query is None:
            return
        if not query.strip():
            messagebox.showerror("Error", "Query cannot be empty.")
            return

        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.search_members(field, query)
            msg = output.getvalue()
        self.display_output(msg)

    def sort_members(self):
        field = simpledialog.askstring("Sort Members", "Sort by? (name, membership_date):")
        if field is None:
            return
        field = field.lower().strip()
        if field not in ["name", "membership_date"]:
            messagebox.showerror("Error", "Invalid field.")
            return

        reverse = messagebox.askyesno("Sort Order", "Sort in descending order?")
        with contextlib.redirect_stdout(StringIO()) as output:
            self.library.sort_members(field, reverse)
            msg = output.getvalue()
        self.display_output(msg)

    def save_data(self):
        try:
            self.library.save_data()
            self.display_output("Data saved successfully!")
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save data: {e}")

    def exit_app(self):
        self.library.save_data()
        self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryGUI(root)
    root.mainloop()