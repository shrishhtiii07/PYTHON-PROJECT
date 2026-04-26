from library import Library

lib = Library()

while True:
    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author: ")
        lib.add_book(title, author)

    elif choice == "2":
        lib.view_books()

    elif choice == "3":
        book_id = int(input("Enter book ID to issue: "))
        lib.issue_book(book_id)

    elif choice == "4":
        book_id = int(input("Enter book ID to return: "))
        lib.return_book(book_id)

    elif choice == "5":
        keyword = input("Enter book name to search: ")
        lib.search_book(keyword)

    elif choice == "6":
        print("Exiting system...")
        break

    else:
        print("Invalid choice!")