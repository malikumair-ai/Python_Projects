# 🏧 ATM Simulation System

A beginner-friendly Python project that simulates the basic functionality of an ATM machine. The application allows users to create an ATM account, log in using a PIN, check their balance, deposit money, withdraw money, and exit the system through a menu-driven interface.

---

# 📌 Project Objective

The objective of this project is to practice Python fundamentals by building a real-world ATM simulation.

This project helps beginners understand how menu-driven applications work while improving logical thinking and problem-solving skills.

---

# 🚀 Features

- Professional Welcome Screen
- Create ATM Account
- Set ATM PIN
- Set Initial Balance
- ATM PIN Verification
- Maximum 3 Login Attempts
- Menu-Driven Interface
- Check Account Balance
- Deposit Money
- Withdraw Money
- Insufficient Balance Detection
- Exit System
- Professional Console Output

---

# 🛠️ Technologies Used

- Python 3.x
- VS Code

---

# 📂 Project Structure

```
atm_simulation_system/
│
├── main.py
├── README.md
└── .gitignore
```

---

# 📖 Concepts Used

- Variables
- Input and Output
- Data Types
- Type Casting
- Strings
- if-elif-else Statements
- while Loop
- break Statement
- Arithmetic Operators
- Comparison Operators
- Logical Thinking
- f-Strings

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The application starts by displaying a professional welcome screen.

Example:

```
============================================================
                ATM SIMULATION SYSTEM
============================================================
```

---

## Step 2 – Create ATM Account

The user creates a new ATM account by entering:

- Account Holder Name
- Account Number
- ATM PIN
- Initial Balance

This information is stored for later verification and transactions.

---

## Step 3 – Verify ATM PIN

The user is asked to enter the ATM PIN.

The application allows a maximum of **three attempts**.

- Correct PIN → Login Successful
- Incorrect PIN → Remaining attempts displayed
- Three incorrect attempts → Account Blocked

---

## Step 4 – Display ATM Menu

After successful login, the application displays the following menu:

1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit

The user selects an option to perform banking operations.

---

## Step 5 – Check Balance

The application displays:

- Account Holder Name
- Account Number
- Current Account Balance

---

## Step 6 – Deposit Money

The user enters an amount to deposit.

The application:

- Validates the amount
- Adds it to the current balance
- Displays the updated balance

---

## Step 7 – Withdraw Money

The user enters the withdrawal amount.

The application:

- Checks whether sufficient balance is available
- Deducts the amount if possible
- Displays the remaining balance
- Shows an error message if funds are insufficient

---

## Step 8 – Exit System

The user can safely exit the ATM system.

A thank-you message is displayed before closing the application.

---

# 💻 Sample Output

```
============================================================
                ATM SIMULATION SYSTEM
============================================================

Welcome to Python National Bank

Create Your ATM Account

Account Holder Name : Muhammad Umair
Account Number      : 2026001
Create ATM PIN      : 1234
Initial Balance     : 50000

============================================================

Enter Your ATM PIN : 1234

Login Successful!

============================================================
                    ATM MENU
============================================================

1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Exit

Enter Your Choice : 1

============================================================
Account Holder : Muhammad Umair
Account Number : 2026001
Available Balance : Rs. 50000.00
============================================================
```

---

# ▶️ How to Run

1. Install Python 3.x.
2. Download or clone this repository.
3. Open the project in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

---

# 📚 Learning Outcomes

After completing this project, you will understand:

- How menu-driven applications work
- How ATM systems perform basic operations
- How to use nested while loops
- How to validate user input
- How to manage account balance
- How to perform deposit and withdrawal operations
- How to build a real-world beginner Python application

---

# 🔮 Future Improvements

Future versions of this project can include:

- Transaction History
- Mini Statement
- Change ATM PIN
- Money Transfer
- Multiple User Accounts
- File Handling
- Database Integration
- Object-Oriented Programming (OOP)
- Graphical User Interface (Tkinter)

---

# 👨‍💻 Author

**Malik Umair**

BS Computer Science  
University of Management and Technology (UMT), Lahore

---

## 🌟 Project Status

✅ Completed Successfully

---

⭐ If you found this project helpful, don't forget to give this repository a Star.