from book import Book
from member import Member

class Library:
    def __init__(self):
        self.books = []
        self.members = []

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

        return f"Book is successfully returned"

    def add_book(self):
        new_book = Book.from_user_input()
        self.books.append(new_book)
        print("Book added successfully")

    def remove_book(self):
        book_isbn = input("Enter book isbn: ")
        found = False
        for book in self.books:
            if book.isbn == book_isbn:
                self.books.remove(book)
                found = True
                print("Book removed successfully")
                break
        if not found:
            print(f"{book_isbn} not in books")

    def update_book(self):
        book_isbn = input("Enter book isbn: ")
        found = False
        for book in self.books:
            if book.isbn == book_isbn:
                print(f"Choose field to update:-\n.ISBN\n.Title\n.Author\n.Publication_date")
                user_input = input("Choice: ").lower().strip()

                valid_fields = ["isbn", "title", "author", "publication_date"]
                if user_input not in valid_fields:
                    print("Invalid field name.")
                    return

                new_value = input(f"Update {user_input}: ")
                setattr(book, user_input, new_value)
                found = True
                print(f"'{user_input}' updated successfully")
                break
        if not found:
            print(f"{book_isbn} not in books")

    def list_books(self):
        for book in self.books:
            print(book)

    def add_member(self):
        new_member = Member.from_user_input()
        self.members.append(new_member)
        print("Member added successfully")

    def remove_member(self):
        member_id = int(input("Enter Member ID: "))
        found = False
        for member in self.members:
            if member.member_id == member_id:
                self.members.remove(member)
                found = True
                print('Member removed successfully')
                break
        if not found:
            print(f"{member_id} not in members")

    def update_member(self):
        member_id = int(input("Enter Member ID: "))
        found = False
        for member in self.members:
            if member.member_id == member_id:
                print(f"Choose field to update:-\n.Name\n.Email")
                user_input = input("Choice: ").lower().strip()

                valid_fields = ["name", "email"]
                if user_input not in valid_fields:
                    print("Invalid field name.")
                    return

                new_value = input(f"Update {user_input}: ")
                setattr(member, user_input, new_value)
                found = True
                print(f"'{user_input}' updated successfully")
                break
        if not found:
            print(f"{member_id} not in members")

    def list_members(self):
        for member in self.members:
            print(member)