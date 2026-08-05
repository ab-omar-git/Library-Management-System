import time
from library import Library

library = Library()

exit = False

def menu():
    print("==============================")
    print("Library Manager")
    print("==============================")
    print(f"Books: {len(library.books)}")
    print(f"Members: {len(library.members)}")
    print("--------------------------")
    print("Commands:")
    print("- List books")
    print("- Add book")
    print("- Remove book")
    print("- Update book")
    print("- Borrow book")
    print("- Return book")
    print("- Sort books")
    print("- Search book")
    print("- List members")
    print("- Add member")
    print("- Remove member")
    print("- Update member")
    print("- Sort members")
    print("- Search member")
    print("- Exit")

def wait_for_continue():
    while True:
        press_enter = input("\nPress enter to return to main menu >> ").strip()
        if not press_enter:
            break

while not exit:
    menu()
    user_input = input("Choice: ").lower().strip()
    if user_input == "exit":
        library.save_data()
        exit = True

    elif user_input == "add book":
        try:
            library.add_book()
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "remove book":
        library.remove_book()
        wait_for_continue()

    elif user_input == "update book":
        try:
            library.update_book()
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "borrow book":
        try:
            print(library.borrow_book())
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "return book":
        try:
            print(library.return_book())
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "list books":
        library.list_books()
        wait_for_continue()

    elif user_input == "sort books":
        library.sort_books()
        wait_for_continue()

    elif user_input == "search book":
        library.search_books()
        wait_for_continue()

    elif user_input == "add member":
        try:
            library.add_member()
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "remove member":
        try:
            library.remove_member()
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "update member":
        try:
            library.update_member()
            wait_for_continue()
        except ValueError as e:
            print(f"Error: {e}")
            wait_for_continue()

    elif user_input == "list members":
        library.list_members()
        wait_for_continue()

    elif user_input == "sort members":
        library.sort_members()
        wait_for_continue()

    elif user_input == "search member":
        library.search_members()
        wait_for_continue()

    else:
        print(f"Your choice '{user_input}' is not recognized. Please check for misspelling and try again.'")
        time.sleep(2)