library = {
    "Python101": "Available",
    "DataScience": "Available",
    "Algorithms": "Available"
}

while True:
    print("\n--- Library System Menu ---")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")
    
    choice = input("Select your choice (1-5): ")

    # 1. ADD BOOK
    if choice == "1":
        book = input("Enter the name of the book to add: ")
        if book in library:
            print(f"Error: '{book}' is already in the system.")
        else:
            library[book] = "Available"
            print(f"Success: '{book}' has been added.")

    # 2. BORROW BOOK
    elif choice == "2":
        book = input("Enter the name of the book you want to borrow: ")
        if book in library:
            if library[book] == "Available":
                library[book] = "Borrowed"
                print(f"Success: You have borrowed '{book}'.")
            else:
                print(f"Sorry: '{book}' is currently borrowed by someone else.")
        else:
            print("Error: This book does not exist in our library.")

    # 3. RETURN BOOK
    elif choice == "3":
        book = input("Enter the name of the book you are returning: ")
        if book in library:
            if library[book] == "Borrowed":
                library[book] = "Available"
                print(f"Success: Thank you for returning '{book}'.")
            else:
                print(f"Note: '{book}' was already marked as Available.")
        else:
            print("Error: This book record was not found.")

    # 4. VIEW ALL
    elif choice == "4":
        print("\n--- Current Inventory ---")
        # .items() allows us to get both the Key (book) and Value (status)
        for book, status in library.items():
            print(f"Title: {book:15} | Status: {status}")

    # 5. EXIT
    elif choice == "5":
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice, please try again.")