from library import Library

library = Library()

exit = False

while not exit:
    print(f">Add book\n>Remove book\n>Update book\n>Borrow book\n>Return book\n>List books\n>Sort books\n>Search book\n>Add member\n>Remove member\n>Update member\n>List members\n>Sort members\n>Search member\n>Exit")
    user_input = input("Choice: ").lower()
    if user_input == "exit":
        library.save_data()
        exit = True

    elif user_input == "add book":
        try:
            library.add_book()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "remove book":
        library.remove_book()

    elif user_input == "update book":
        try:
            library.update_book()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "borrow book":
        try:
            print(library.borrow_book())
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "return book":
        try:
            print(library.return_book())
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "list books":
        library.list_books()

    elif user_input == "sort books":
        library.sort_books()

    elif user_input == "search book":
        library.search_books()

    elif user_input == "add member":
        try:
            library.add_member()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "remove member":
        try:
            library.remove_member()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "update member":
        try:
            library.update_member()
        except ValueError as e:
            print(f"Error: {e}")

    elif user_input == "list members":
        library.list_members()

    elif user_input == "sort members":
        library.sort_members()

    elif user_input == "search member":
        library.search_members()

    else:
        print("Invalid choice")