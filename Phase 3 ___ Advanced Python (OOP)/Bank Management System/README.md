# 🏦 Bank Management System

A professional Command-Line Interface (CLI) application built with **Python** using **Object-Oriented Programming (OOP)** principles. This project simulates a basic banking system where users can create accounts, deposit and withdraw money, transfer funds, and manage customer accounts. All account information is automatically stored in a JSON file for persistent data storage.

---

# 📌 Project Objective

The objective of this project is to practice Python programming by developing a real-world banking application using Object-Oriented Programming (OOP), modular programming, and JSON file handling.

This project demonstrates how multiple Python modules work together to create a maintainable, scalable, and professional application.

---

# 🚀 Features

- 🏦 Create Bank Account
- 👤 View All Accounts
- 🔍 Search Account
- 💰 Deposit Money
- 💸 Withdraw Money
- 🔄 Transfer Money
- 🗑️ Delete Account
- 📊 Count Total Accounts
- 💾 Automatic Data Saving (JSON)
- 📂 Automatic Data Loading
- 🔐 PIN Validation
- ✅ Duplicate Account Number Validation
- ⚠️ Input Validation
- 📱 Menu-Driven Interface
- 🧩 Modular Project Structure

---

# 🛠️ Technologies Used

- Python 3.x
- Object-Oriented Programming (OOP)
- JSON
- File Handling
- Visual Studio Code (VS Code)

---

# 📂 Project Structure

```text
bank_management_system/
│
├── account.py
├── bank.py
├── file_handler.py
├── utils.py
├── main.py
├── README.md
├── .gitignore
│
└── data/
    └── accounts.json
```

---

# 📖 Python Concepts Used

## Core Python

- Variables
- Data Types
- Operators
- User Input
- Conditional Statements
- Loops
- Functions
- Modules
- Exception Handling

---

## Object-Oriented Programming (OOP)

- Classes
- Objects
- Constructors (`__init__`)
- Instance Variables
- Instance Methods
- Static Methods
- Encapsulation
- Composition
- Modular Programming

---

## Data Structures

- Lists
- Dictionaries
- Objects

---

## File Handling

- JSON File
- Read Data
- Write Data
- Automatic Save
- Automatic Load

---

# 📁 Modules Overview

## 📄 account.py

This module contains the **Account** class.

Responsibilities:

- Store account information
- Deposit money
- Withdraw money
- Display account details

---

## 📄 bank.py

This is the core module of the application.

Responsibilities:

- Create Account
- Search Account
- View Accounts
- Deposit Money
- Withdraw Money
- Transfer Money
- Delete Account
- Count Accounts

---

## 📄 file_handler.py

Responsible for handling JSON files.

Responsibilities:

- Save account data
- Load account data
- Maintain persistent storage

---

## 📄 utils.py

Contains reusable helper methods.

Responsibilities:

- Display formatted headers
- Print success messages
- Print error messages
- Validate PIN
- Validate Amount

---

## 📄 main.py

Application entry point.

Responsibilities:

- Display Menu
- Handle User Input
- Call Bank Methods
- Run the Application

---

# ⚙️ Project Workflow

## Step 1

Launch the application.

---

## Step 2

Create one or more bank accounts.

Each account contains:

- Account Number
- Account Holder Name
- PIN
- Initial Balance

---

## Step 3

Store accounts as Account objects.

---

## Step 4

Save account objects into a JSON file.

---

## Step 5

Automatically load accounts when the application starts.

---

## Step 6

Perform banking operations:

- Deposit
- Withdraw
- Transfer
- Delete

---

## Step 7

Automatically update the JSON file after every transaction.

---

# 💻 Sample Output

```text
============================================================
                 BANK MANAGEMENT SYSTEM
============================================================

1. Create Account
2. View All Accounts
3. Search Account
4. Deposit Money
5. Withdraw Money
6. Transfer Money
7. Delete Account
8. Count Accounts
9. Exit
```

---

# ▶️ How to Run

## Clone Repository

```bash
git clone <repository-link>
```

---

## Move into Project Folder

```bash
cd bank_management_system
```

---

## Run Application

```bash
python main.py
```

---

# 📚 Learning Outcomes

After completing this project, you will understand:

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors
- Instance Methods
- Static Methods
- Composition
- Modular Programming
- CRUD Operations
- JSON File Handling
- Automatic Data Persistence
- Exception Handling
- Menu-Driven Applications
- Real-World Banking Logic

---

# 🔒 Validations Implemented

- Duplicate Account Number Check
- 4-Digit PIN Validation
- Invalid Amount Validation
- Negative Balance Prevention
- Insufficient Balance Check
- Receiver Account Validation
- Self-Transfer Prevention

---

# 📈 Future Improvements (Version 2.0)

Future versions of this project can include:

- 🔐 PIN Hashing
- 🔑 User Login System
- 🔄 Change PIN
- 🏦 Savings & Current Accounts
- 💳 Transaction History
- 📄 Mini Statement
- 📅 Transaction Date & Time
- 💹 Interest Calculation
- 📤 Export Transactions to CSV
- 🗄️ SQLite/MySQL Database
- 🌐 Web Version using Flask or Django
- 🖥️ GUI Version using Tkinter

---

# 📊 Skills Demonstrated

- Python Programming
- Object-Oriented Programming
- Modular Development
- JSON Data Management
- File Handling
- Banking Logic Implementation
- CRUD Operations
- Input Validation
- Software Design Principles

---

# 👨‍💻 Author

**Malik Umair**

BS Computer Science

University of Management and Technology (UMT), Lahore

---

# 🌟 Project Status

✅ Completed Successfully

---

# ⭐ Support

If you found this project helpful, consider giving this repository a **Star ⭐** on GitHub.

---

## 🚀 Version

**Current Version:** **v1.0**