# 🔐 Password Strength Checker

A beginner-friendly Python project that analyzes the strength of a password based on different security criteria. The application checks the password length, uppercase letters, lowercase letters, digits, and special characters, then classifies the password as **Weak**, **Medium**, or **Strong**.

---

# 📌 Project Objective

The objective of this project is to practice Python fundamentals while building a practical security-related application.

This project helps beginners understand how loops, conditions, string methods, and Boolean variables work together in a real-world scenario.

---

# 🚀 Features

- Welcome Screen
- User Name Input
- Password Input
- Password Length Check
- Uppercase Letter Detection
- Lowercase Letter Detection
- Number Detection
- Special Character Detection
- Password Score Calculation
- Password Strength Classification
- Password Improvement Suggestions
- Professional Report Display

---

# 🛠️ Technologies Used

- Python 3.x
- VS Code

---

# 📂 Project Structure

```
password_strength_checker/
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
- Boolean Variables
- String Methods
- for Loop
- if-elif-else
- Arithmetic Operators
- Comparison Operators
- Logical Thinking
- f-Strings

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The program starts by displaying a professional welcome screen using formatted output.

Example:

```
============================================================
           PASSWORD STRENGTH CHECKER
============================================================
```

---

## Step 2 – Collect User Information

The user enters:

- Name
- Password

The password is stored for further analysis.

---

## Step 3 – Initialize Boolean Variables

The following Boolean variables are initialized as `False`:

- has_upper
- has_lower
- has_digit
- has_special

These variables help determine whether the password contains the required security elements.

---

## Step 4 – Analyze Password

A `for` loop checks every character in the password.

The program uses built-in string methods:

- `isupper()`
- `islower()`
- `isdigit()`

It also checks whether the password contains special characters.

---

## Step 5 – Calculate Password Score

The program awards one point for each of the following:

- Password length is at least 8 characters
- Contains uppercase letter
- Contains lowercase letter
- Contains digit
- Contains special character

Maximum Score:

```
5 / 5
```

Based on the score:

- 0–2 → Weak
- 3–4 → Medium
- 5 → Strong

---

## Step 6 – Display Password Analysis Report

The application displays a complete report containing:

- User Name
- Password Length
- Uppercase Status
- Lowercase Status
- Number Status
- Special Character Status
- Password Score
- Password Strength
- Suggestions for Improvement

---

# 💻 Sample Output

```
============================================================
           PASSWORD STRENGTH CHECKER
============================================================

Enter Your Name : Muhammad Umair
Enter Your Password : Umair@123

============================================================
          PASSWORD ANALYSIS REPORT
============================================================

User Name             : Muhammad Umair
Password Length       : 9 Characters
Contains Uppercase    : True
Contains Lowercase    : True
Contains Number       : True
Contains Special Char : True

------------------------------------------------------------

Password Score        : 5/5
Password Strength     : STRONG ✅

------------------------------------------------------------

Suggestions:
✅ Excellent! Your password is highly secure.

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

- How to analyze strings
- How to use Boolean variables
- How to use loops effectively
- How to apply conditional statements
- How to calculate scores
- How to classify results
- How to build a beginner-friendly security application

---

# 🔮 Future Improvements

Future versions of this project can include:

- Hidden Password Input (`getpass` Module)
- Password Generator
- Common Password Detection
- Password History Check
- Password Expiry Checker
- File Handling
- Graphical User Interface (Tkinter)
- Database Integration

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