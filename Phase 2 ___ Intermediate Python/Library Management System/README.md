# 📚 Library Management System

A professional Command-Line Interface (CLI) application built with Python to manage library books efficiently. This project allows users to add, view, search, update, delete, issue, return, and count books through a simple menu-driven interface.

---

# 📌 Project Objective

The objective of this project is to practice Python programming by building a real-world Library Management System. It demonstrates how to perform CRUD (Create, Read, Update, Delete) operations using lists, dictionaries, and functions while implementing book issue and return functionality.

---

# 🚀 Features

- ➕ Add New Book
- 📋 View All Books
- 🔍 Search Book by ID
- ✏️ Update Book Details
- 🗑️ Delete Book
- 📖 Issue Book
- 📚 Return Book
- 📊 Count Total Books
- 📗 Count Available Books
- 📕 Count Issued Books
- 📱 Menu-Driven Interface
- 🎯 Professional Console Output

---

# 🛠️ Technologies Used

- Python 3.x
- Visual Studio Code (VS Code)

---

# 📂 Project Structure

```
library_management_system/
│
├── main.py
├── README.md
└── .gitignore
```

---

# 📖 Concepts Used

This project covers the following Python concepts:

- Functions
- Lists
- Dictionaries
- Variables
- User Input
- if-elif-else Statements
- for Loop
- while Loop
- CRUD Operations
- Menu-Driven Programming
- Dictionary Operations
- List Operations
- String Formatting (f-Strings)

---

# 📚 Book Information

Each book record stores the following information:

- Book ID
- Book Title
- Author Name
- Book Category
- Book Status (Available / Issued)

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The application starts with a professional welcome message.

---

## Step 2 – Create Library Database

An empty list is created to store all book records.

```python
books = []
```

---

## Step 3 – Add Book

The user enters:

- Book ID
- Book Title
- Author Name
- Book Category

Every newly added book is automatically assigned the status:

```
Available
```

---

## Step 4 – View Books

Displays all books stored in the library.

Information displayed includes:

- Book ID
- Title
- Author
- Category
- Status

---

## Step 5 – Search Book

Searches for a book using its Book ID.

If found, complete book details are displayed.

---

## Step 6 – Update Book

Allows the user to update:

- Book Title
- Author Name
- Book Category

---

## Step 7 – Delete Book

Deletes a book record using the Book ID.

---

## Step 8 – Issue Book

When a book is issued:

```
Status = Issued
```

If the book is already issued, the system displays an appropriate message.

---

## Step 9 – Return Book

When a book is returned:

```
Status = Available
```

If the book is already available, the system informs the user.

---

## Step 10 – Count Books

Displays:

- Total Books
- Available Books
- Issued Books

---

## Step 11 – Exit

Safely closes the application with a professional thank-you message.

---

# 💻 Sample Output

```
============================================================
            LIBRARY MANAGEMENT SYSTEM
============================================================

1. Add Book
2. View Books
3. Search Book
4. Update Book
5. Delete Book
6. Issue Book
7. Return Book
8. Count Books
9. Exit

Enter Your Choice: 1

Enter Book ID: B001
Enter Book Title: Python Programming
Enter Author Name: Eric Matthes
Enter Book Category: Programming

Book Added Successfully!
```

---

# ▶️ How to Run

### 1. Clone the Repository

```bash
git clone <repository-link>
```

### 2. Open the Project Folder

```bash
cd library_management_system
```

### 3. Run the Program

```bash
python main.py
```

---

# 📚 Learning Outcomes

After completing this project, you will understand:

- How CRUD applications work
- How to use Lists and Dictionaries together
- How to manage records using Python
- How to implement Search functionality
- How to Update and Delete records
- How to implement Issue and Return logic
- How to count records based on conditions
- How to build professional menu-driven applications
- How to write clean and modular Python code

---

# 🔮 Future Improvements

Future versions of this project can include:

- 💾 Save Books in JSON File
- 📂 Load Books Automatically
- 🗄️ SQLite/MySQL Database Integration
- 📅 Book Issue Date
- ⏰ Return Due Date
- 💰 Fine Calculation
- 👤 Borrower Information
- 🔍 Search by Book Title or Author
- 📄 Export Book Records to CSV
- 📑 Export Reports to PDF
- 🖥️ GUI using Tkinter
- 🌐 Web Version using Flask or Django

---

# 👨‍💻 Author

**Muhammad Umair**

BS Computer Science  
University of Management and Technology (UMT), Lahore

---

## 🌟 Project Status

✅ Completed Successfully

---

## ⭐ Support

If you found this project helpful, don't forget to give this repository a **Star ⭐** on GitHub.