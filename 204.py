# Library Book Tracker using python programming language 

books = []

while True:
    print("\n===== LIBRARY BOOK TRACKER =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added successfully!")

    elif choice == "2":
        print("\nAvailable Books:")

        if books:
            for i, book in enumerate(books, start=1):
                print(i, ".", book)
        else:
            print("No books available.")

    elif choice == "3":
        book = input("Enter book name to search: ")

        if book in books:
            print("Book found!")
        else:
            print("Book not found!")

    elif choice == "4":
        book = input("Enter book name to remove: ")

        if book in books:
            books.remove(book)
            print("Book removed successfully!")
        else:
            print("Book not found!")

    elif choice == "5":
        print("Thank you for using Library Book Tracker!")
        break

    else:
        print("Invalid choice!")
      
