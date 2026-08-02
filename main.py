books = []
members = []

exit = False

def books_requirements():
    isbn = input("Enter the isbn: ")
    title = input("Enter the title: ").lower()
    author = input("Enter the author: ").lower()
    publication_date = input("Enter the publication date: ").lower()

    book_data = {
        "isbn": isbn,
        "title": title.title(),
        "author": author.title(),
        "publication_date": publication_date,
        "is_borrowed": False,
        "borrowed_by": None
    }

    return book_data

def members_requirements():
    member_id = int(input("Enter Member ID: "))
    name = input("Enter Member Name: ").lower()
    email = input("Enter Member Email: ").lower()
    membership_date = input("Enter membership date: ")

    members_data = {
        "member_id": member_id,
        "name": name.capitalize(),
        "email": email,
        "membership_date": membership_date,
        "borrowed_books": []
    }

    return members_data

def borrow_book(members, books):
    book_isbn = input("Enter book isbn: ")
    member_id = int(input("Enter Member ID: "))
    found_book = False
    found_member = False

    book_index = None
    member_index = None

    for idx, member in enumerate(members):
        if member["member_id"] == member_id:
            found_member = True
            member_index = idx
            break

    for idx, book in enumerate(books):
        if book["isbn"] == book_isbn:
            found_book = True
            book_index = idx
            break

    if not found_member:
        return f"{member_id} not in members"
    elif not found_book:
        return f"{book_isbn} not in books"

    if found_book and found_member:
        if not books[book_index]["is_borrowed"]:
            books[book_index]["is_borrowed"] = True
            books[book_index]["borrowed_by"] = member_id
        else:
            return f"{book_isbn} is borrowed by someone else, please wait for it to be returned."

        members[member_index]["borrowed_books"].append(book_isbn)

    return f"Book is successfully borrowed"

def return_book(members, books):
    book_isbn = input("Enter book isbn: ")
    member_id = int(input("Enter Member ID: "))
    found_book = False
    found_member = False
    book_index = None
    member_index = None

    for idx, member in enumerate(members):
        if member["member_id"] == member_id:
            found_member = True
            member_index = idx
            break

    for idx, book in enumerate(books):
        if book["isbn"] == book_isbn:
            found_book = True
            book_index = idx
            break

    if not found_member:
        return f"{member_id} not in members"
    elif not found_book:
        return f"{book_isbn} not in books"

    if found_member and found_book:
        if books[book_index]["is_borrowed"]:
            if books[book_index]["borrowed_by"] == member_id:
                books[book_index]["is_borrowed"] = False
                books[book_index]["borrowed_by"] = None
                members[member_index]["borrowed_books"].remove(book_isbn)
            else:
                return f"Member {member_id} did not borrow book '{book_isbn}' and so they cannot return book"
        else:
            return f"Book {book_isbn} is not borrowed by anyone and thus you are unable to return book"

    return f"Book is successfully returned"

def add_book(books):
    book_data = books_requirements()
    books.append(book_data)

def remove_book(books):
    book_isbn = input("Enter book isbn: ")
    found = False
    for book in books:
        if book["isbn"] == book_isbn:
            books.remove(book)
            found = True
            break
    if not found:
        print(f"{book_isbn} not in books")

def update_book(books):
    book_isbn = input("Enter book isbn: ")
    found = False
    for book in books:
        if book["isbn"] == book_isbn:
            print(f"Choose field to update:-\n.ISBN\n.Title\n.Author\n.Publication_date")
            user_input = input("Choice: ").lower()
            book[user_input] = input(f"Update {user_input}: ")
            found = True
            break
    if not found:
        print(f"{book_isbn} not in books")

def list_books(books):
    for book in books:
        print(book)

def add_member(members):
    member_data = members_requirements()
    members.append(member_data)

def remove_member(members):
    member_id = int(input("Enter Member ID: "))
    found = False
    for member in members:
        if member["member_id"] == member_id:
            members.remove(member)
            found = True
            break
    if not found:
        print(f"{member_id} not in members")

def update_member(members):
    member_id = int(input("Enter Member ID: "))
    found = False
    for member in members:
        if member["member_id"] == member_id:
            print(f"Choose field to update:-\n.Name\n.Email\n.Borrowed_books")
            user_input = input("Choice: ").lower()
            member[user_input] = input(f"Update {user_input}: ")
            found = True
            break
    if not found:
        print(f"{member_id} not in members")

def list_members(members):
    for member in members:
        print(member)

while not exit:
    print(f">Add book\n>Remove book\n>Update book\n>Borrow book\n>Return book\n>List books\n>Add member\n>Remove member\n>Update member\n>List members\n>Exit")
    user_input = input("Choice: ").lower()
    if user_input == "exit":
        exit = True

    elif user_input == "add book":
        add_book(books)

    elif user_input == "remove book":
        remove_book(books)

    elif user_input == "update book":
        update_book(books)

    elif user_input == "borrow book":
        print(borrow_book(members, books))

    elif user_input == "return book":
        print(return_book(members, books))

    elif user_input == "list books":
        list_books(books)

    elif user_input == "add member":
        add_member(members)

    elif user_input == "remove member":
        remove_member(members)

    elif user_input == "update member":
        update_member(members)

    elif user_input == "list members":
        list_members(members)

    else:
        print("Invalid choice")