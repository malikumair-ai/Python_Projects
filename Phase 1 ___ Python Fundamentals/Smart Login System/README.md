# 🔐 Smart Login System

A beginner-friendly Python project that simulates a real-world login system. The application verifies the username and password, allows a maximum of three login attempts, and locks the account after consecutive failed attempts.

---

# 📌 Project Objective

The objective of this project is to understand how authentication systems work while practicing Python fundamentals.

This project introduces decision-making, loops, counters, and logical operators through a practical mini application.

---

# 🚀 Features

- Professional Welcome Screen
- Predefined System Credentials
- User Login Authentication
- Username Verification
- Password Verification
- Maximum 3 Login Attempts
- Remaining Attempts Display
- Account Lock Simulation
- Login Success Message
- Login Summary Report
- Professional Output Formatting

---

# 🛠️ Technologies Used

- Python 3.x
- VS Code

---

# 📂 Project Structure

```
smart_login_system/
│
├── main.py
├── README.md
└── .gitignore
```

---

# 📖 Concepts Used

- Variables
- Input and Output
- Strings
- if-else Statements
- while Loop
- break Statement
- Comparison Operators
- Logical Operators (`and`)
- Counter Variables
- f-Strings

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The program starts by displaying a professional welcome message.

Example:

```
============================================================
                SMART LOGIN SYSTEM
============================================================
```

---

## Step 2 – Define System Credentials

The application stores predefined login credentials.

Example:

- Username: `admin`
- Password: `Admin@123`

These credentials are used to authenticate the user.

---

## Step 3 – Accept User Input

The user enters:

- Username
- Password

The entered values are compared with the predefined credentials.

---

## Step 4 – Verify Login Credentials

The program checks whether both username and password are correct.

If both values match:

- Login Successful

Otherwise:

- Login Failed

---

## Step 5 – Display Login Report

After verification, the application displays a professional report including:

- Entered Username
- Login Status
- Access Level
- Status Message

---

## Step 6 – Login Attempts Management

The program allows a maximum of **three login attempts**.

- First incorrect attempt → 2 attempts remaining
- Second incorrect attempt → 1 attempt remaining
- Third incorrect attempt → Account Locked

The user can successfully log in before all attempts are exhausted.

---

# 💻 Sample Output

```
============================================================
                SMART LOGIN SYSTEM
============================================================

Welcome! Please Login to Continue.

Enter Username : admin
Enter Password : Admin@123

Login Successful!

============================================================
                    LOGIN REPORT
============================================================

Entered Username : admin
Login Status     : SUCCESS
Access Level     : Administrator
Message          : Welcome to the System!

============================================================
```

---

# 💻 Failed Login Example

```
Enter Username : admin
Enter Password : abc123

Login Failed!
You have 2 attempt(s) remaining.

Enter Username : admin
Enter Password : 123456

Login Failed!
You have 1 attempt(s) remaining.

Enter Username : admin
Enter Password : test123

Your Account Has Been Locked!
Please Contact the Administrator.
```

---

# ▶️ How to Run

1. Install Python 3.x.
2. Clone or download this repository.
3. Open the project in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

---

# 📚 Learning Outcomes

After completing this project, you will understand:

- How login systems work
- How to validate user input
- How to use if-else statements
- How to use while loops
- How to use break statements
- How to manage login attempts
- How to build a beginner-friendly authentication system

---

# 🔮 Future Improvements

Future versions of this project can include:

- Hidden Password Input (`getpass`)
- Forgot Password Feature
- Password Reset
- Multiple User Accounts
- File Handling
- Database Integration
- Object-Oriented Programming (OOP)
- GUI using Tkinter
- User Registration System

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