print("=" * 60)
print("           LIBRARY MANAGEMENT SYSTEM")
print("=" * 60)
print("        Manage Books Efficiently")
print("=" * 60)

# Create Library Database
books = []

# Add Book Function
def add_book():

    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    category = input("Enter Book Category: ")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "status": "Available"
    }

    books.append(book)

    print("\nBook Added Successfully!")

# View Books Function
def view_books():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    print("\n" + "=" * 70)
    print("                 LIBRARY BOOKS")
    print("=" * 70)

    for book in books:

        print(f"Book ID   : {book['id']}")
        print(f"Title     : {book['title']}")
        print(f"Author    : {book['author']}")
        print(f"Category  : {book['category']}")
        print(f"Status    : {book['status']}")
        print("-" * 70)


# Search Book Function
def search_book():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    book_id = input("Enter Book ID to Search: ")

    for book in books:

        if book["id"] == book_id:

            print("\n" + "=" * 60)
            print("               BOOK DETAILS")
            print("=" * 60)
            print(f"Book ID   : {book['id']}")
            print(f"Title     : {book['title']}")
            print(f"Author    : {book['author']}")
            print(f"Category  : {book['category']}")
            print(f"Status    : {book['status']}")
            print("=" * 60)

            return

    print("\nBook Not Found!")


# Update Book Function
def update_book():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    book_id = input("Enter Book ID to Update: ")

    for book in books:

        if book["id"] == book_id:

            print("\nEnter New Book Details")

            book["title"] = input("Enter Book Title: ")
            book["author"] = input("Enter Author Name: ")
            book["category"] = input("Enter Book Category: ")

            print("\nBook Updated Successfully!")

            return

    print("\nBook Not Found!")

# Delete Book Function
def delete_book():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    book_id = input("Enter Book ID to Delete: ")

    for book in books:

        if book["id"] == book_id:

            books.remove(book)

            print("\nBook Deleted Successfully!")

            return

    print("\nBook Not Found!")

# Issue Book Function
def issue_book():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    book_id = input("Enter Book ID to Issue: ")

    for book in books:

        if book["id"] == book_id:

            if book["status"] == "Issued":
                print("\nBook is already issued!")
            else:
                book["status"] = "Issued"
                print("\nBook Issued Successfully!")

            return

    print("\nBook Not Found!")

# Return Book Function
def return_book():

    if len(books) == 0:
        print("\nNo Books Available.")
        return

    book_id = input("Enter Book ID to Return: ")

    for book in books:

        if book["id"] == book_id:

            if book["status"] == "Available":
                print("\nBook is already available in the library!")
            else:
                book["status"] = "Available"
                print("\nBook Returned Successfully!")

            return

    print("\nBook Not Found!")

# Count Books Function
def count_books():

    total_books = len(books)

    available_books = 0
    issued_books = 0

    for book in books:

        if book["status"] == "Available":
            available_books += 1
        else:
            issued_books += 1

    print("\n" + "=" * 60)
    print("             LIBRARY SUMMARY")
    print("=" * 60)
    print(f"Total Books      : {total_books}")
    print(f"Available Books  : {available_books}")
    print(f"Issued Books     : {issued_books}")
    print("=" * 60)

# Main Menu
while True:

    print("\n" + "=" * 60)
    print("           LIBRARY MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Issue Book")
    print("7. Return Book")
    print("8. Count Books")
    print("9. Exit")
    print("=" * 60)

    choice = input("Enter Your Choice (1-9): ")


    # Function Calling
    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_book()

    elif choice == "5":
        delete_book()

    elif choice == "6":
        issue_book()

    elif choice == "7":
        return_book()

    elif choice == "8":
        count_books()

    elif choice == "9":

        print("\n" + "=" * 60)
        print(" THANK YOU FOR USING LIBRARY MANAGEMENT SYSTEM")
        print("=" * 60)
        print("Good Bye! Happy Reading 📚")
        print("=" * 60)

        break

    else:
        print("\nInvalid Choice! Please Try Again.")