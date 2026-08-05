import json
import os
import utils
from book import Book
from member import Member

class Library:
    def __init__(self):
        script_dir = os.path.dirname(os.path.abspath(__file__))

        self.books_file = os.path.join(script_dir, "data", "books.json")
        self.members_file = os.path.join(script_dir, "data", "members.json")

        os.makedirs(os.path.join(script_dir, "data"), exist_ok=True)

        self.books = []
        self.members = []

        self.load_data()

    def load_data(self):
        if os.path.exists(self.books_file):
            with open(self.books_file, "r") as f:
                books_data = json.load(f)
                self.books = [Book.from_dict(book_dict) for book_dict in books_data]
        else:
            self.books = []

        if os.path.exists(self.members_file):
            with open(self.members_file, "r") as f:
                members_data = json.load(f)
                self.members = [Member.from_dict(member_dict) for member_dict in members_data]
        else:
            self.members = []

    def save_data(self):
        with open(self.books_file, "w") as f:
            books_data = [book.to_dict() for book in self.books]
            json.dump(books_data, f, indent=4)

        with open(self.members_file, "w") as f:
            members_data = [member.to_dict() for member in self.members]
            json.dump(members_data, f, indent=4)

    def borrow_book(self):
        book_isbn = input("Enter book isbn: ")
        member_id = int(input("Enter Member ID: "))
        found_book = False
        found_member = False

        book_index = None
        member_index = None

        for idx, member in enumerate(self.members):
            if member.member_id == member_id:
                found_member = True
                member_index = idx
                break

        for idx, book in enumerate(self.books):
            if book.isbn == book_isbn:
                found_book = True
                book_index = idx
                break

        if not found_member:
            return f"{member_id} not in members"
        elif not found_book:
            return f"{book_isbn} not in books"

        if found_book and found_member:
            if not self.books[book_index].is_borrowed:
                self.books[book_index].is_borrowed = True
                self.books[book_index].borrowed_by = member_id
            else:
                return f"{book_isbn} is borrowed by someone else, please wait for it to be returned."

            self.members[member_index].borrowed_books.append(book_isbn)

        self.save_data()
        return f"Book is successfully borrowed"

    def return_book(self):
        book_isbn = input("Enter book isbn: ")
        member_id = int(input("Enter Member ID: "))
        found_book = False
        found_member = False
        book_index = None
        member_index = None

        for idx, member in enumerate(self.members):
            if member.member_id == member_id:
                found_member = True
                member_index = idx
                break

        for idx, book in enumerate(self.books):
            if book.isbn == book_isbn:
                found_book = True
                book_index = idx
                break

        if not found_member:
            return f"{member_id} not in members"
        elif not found_book:
            return f"{book_isbn} not in books"

        if found_member and found_book:
            if self.books[book_index].is_borrowed:
                if self.books[book_index].borrowed_by == member_id:
                    self.books[book_index].is_borrowed = False
                    self.books[book_index].borrowed_by = None
                    self.members[member_index].borrowed_books.remove(book_isbn)
                else:
                    return f"Member {member_id} did not borrow book '{book_isbn}' and so they cannot return book"
            else:
                return f"Book {book_isbn} is not borrowed by anyone and thus you are unable to return book"

        self.save_data()
        return f"Book is successfully returned"

    def add_book(self):
        new_book = Book.from_user_input()
        for book in self.books:
            if book.isbn == new_book.isbn:
                print(f"Book ISBN: {new_book.isbn} already exists. Cannot add duplicate book.")
                return
        self.books.append(new_book)
        self.save_data()
        print("Book added successfully")

    def remove_book(self):
        book_isbn = input("Enter book isbn: ")
        book_index = None
        for idx,book in enumerate(self.books):
            if book.isbn == book_isbn:
                if book.is_borrowed:
                    print(f"Cannot remove book '{book.title}' (ISBN: {book.isbn}). It is currently borrowed by member ID: {book.borrowed_by}")
                    print("Please return the book before removing it.")
                    return
                else:
                    book_index = idx
                    break
        if book_index is None:
            print(f"{book_isbn} not in books")
        else:
            self.books.pop(book_index)
            self.save_data()
            print("Book removed successfully")

    def update_book(self):
        book_isbn = input("Enter book isbn: ")
        found = False
        for book in self.books:
            if book.isbn == book_isbn:
                print(f"Choose field to update:-\n- Title\n- Author\n- Publication_date")
                user_input = input("Choice: ").lower().strip()

                valid_fields = ["title", "author", "publication_date"]
                if user_input not in valid_fields:
                    print("Invalid field name.")
                    return

                new_value = input(f"Update {user_input}: ")

                if user_input == "title" or user_input == "author":
                    new_value = utils.validate_non_empty(new_value, user_input.capitalize())

                setattr(book, user_input, new_value)
                found = True
                self.save_data()
                print(f"'{user_input}' updated successfully")
                break
        if not found:
            print(f"{book_isbn} not in books")

    def list_books(self):
        for book in self.books:
            print(book)

    def add_member(self):
        member_id = 0
        if not self.members:
            member_id = 1
        else:
            member_id = len(self.members) + 1
        new_member = Member.from_user_input(member_id)
        for member in self.members:
            if member.member_id == new_member.member_id:
                print(f"Member with member ID: {new_member.member_id} already exists.")
                return
        self.members.append(new_member)
        self.save_data()
        print("Member added successfully")

    def remove_member(self):
        member_id = input("Enter Member ID: ")
        if not member_id.isdigit():
            print("Member ID must be a number")
            return
        else:
            member_id = int(member_id)

        member_index = None
        for idx,member in enumerate(self.members):
            if member.member_id == member_id:
                if member.borrowed_books:
                    print(f"Cannot remove member {member_id}. They have borrowed books: {', '.join(member.borrowed_books)}")
                    print("Please return all books before removing this member.")
                    return
                else:
                    member_index = idx
                    break
        if member_index is None:
            print(f"{member_id} not in members")
        else:
            self.members.pop(member_index)
            self.save_data()
            print("Member removed successfully")

    def update_member(self):
        member_id = input("Enter Member ID: ")
        if not member_id.isdigit():
            print("Member ID must be a number")
            return
        else:
            member_id = int(member_id)

        found = False
        for member in self.members:
            if member.member_id == member_id:
                print(f"Choose field to update:-\n- Name\n- Email")
                user_input = input("Choice: ").lower().strip()

                valid_fields = ["name", "email"]
                if user_input not in valid_fields:
                    print("Invalid field name.")
                    return

                new_value = input(f"Update {user_input}: ")

                if user_input == "name":
                    new_value = utils.validate_non_empty(new_value, "Name")
                elif user_input == "email":
                    new_value = utils.validate_email(new_value)

                setattr(member, user_input, new_value)
                found = True
                self.save_data()
                print(f"'{user_input}' updated successfully")
                break
        if not found:
            print(f"{member_id} not in members")

    def list_members(self):
        for member in self.members:
            print(member)

    def search_books(self):
        print("Search books by:-")
        print("- Title")
        print("- Author")
        print("- ISBN")
        user_choice = input("Choice: ").lower().strip()

        choices = ["title", "author", "isbn"]
        if user_choice not in choices:
            print("Invalid choice.")
            return

        print(f"Enter book {user_choice}")
        user_input = input("-> ").lower().strip()
        if not user_input:
            print("Search query cannot be empty.")
            return

        results = []
        found = False
        for book in self.books:
            value = getattr(book, user_choice)
            if user_input in value.lower():
                results.append(book)
                found = True
        if not found:
            print(f"No book with {user_choice.capitalize()}: {user_input.title()} found.")
        else:
            for book in results:
                print(book)

    def search_members(self):
        print("Search members by:-")
        print("- Name")
        print("- ID")
        user_choice = input("Choice: ").lower().strip()

        choices = ["name", "id"]
        if user_choice not in choices:
            print("Invalid choice.")
            return

        if user_choice == "id":
            user_choice = "member_id"

        print(f"Enter member {user_choice}")
        user_input = input("-> ").lower().strip()
        if user_choice == "member_id":
            if not user_input.isdigit():
                print("Invalid Member ID. Must be a number.")
                return
            user_input = int(user_input)

        results = []
        found = False
        for member in self.members:
            value = getattr(member, user_choice)
            if str(user_input).lower() in str(value).lower():
                results.append(member)
                found = True

        if not found:
            display_fields = {"name": "Name", "member_id": "ID"}
            print(f"No member with {display_fields.get(user_choice, user_choice)}: {user_input} found.")
        else:
            for member in results:
                print(member)

    def sort_books(self):
        print("Select field to sort by:")
        print("- Title")
        print("- Author")
        print("- Publication date")
        user_choice = input("Choice: ").lower().strip()

        if user_choice not in ["title", "author", "publication date"]:
            print("Invalid field choice.")
            return

        if user_choice == "publication date": user_choice = "publication_date"

        sort_order = input("Sort in descending order? (y/n): ").lower().strip()
        if sort_order not in ["y", "n"]:
            print("Invalid sort order choice. Sorting in ascending order by default.")
            sorted_output = sorted(self.books, key=lambda book: getattr(book, user_choice).lower())
            for book in sorted_output:
                print(book)
        elif sort_order == "y":
            print("Showing books sorted in descending order.")
            sorted_output = sorted(self.books, key=lambda book: getattr(book, user_choice).lower(), reverse=True)
            for book in sorted_output:
                print(book)
        else:
            print("Showing books sorted in ascending order.")
            sorted_output = sorted(self.books, key=lambda book: getattr(book, user_choice).lower())
            for book in sorted_output:
                print(book)

    def sort_members(self):
        print("Select field to sort by:")
        print("- Name")
        print("- Membership Date")
        user_choice = input("Choice: ").lower().strip()
        if user_choice not in ["name", "membership date"]:
            print("Invalid field choice.")
            return
        if user_choice == "membership date": user_choice = "membership_date"

        sort_order = input("Sort in descending order? (y/n): ").lower().strip()
        if sort_order not in ["y", "n"]:
            print("Invalid sort order choice. Sorting in ascending order by default.")
            sorted_output = sorted(self.members, key=lambda member: getattr(member, user_choice).lower())
            for member in sorted_output:
                print(member)
        elif sort_order == "y":
            print("Showing members sorted in descending order.")
            sorted_output = sorted(self.members, key=lambda member: getattr(member, user_choice).lower(), reverse=True)
            for member in sorted_output:
                print(member)
        else:
            print("Showing members sorted in ascending order.")
            sorted_output = sorted(self.members, key=lambda member: getattr(member, user_choice).lower())
            for member in sorted_output:
                print(member)