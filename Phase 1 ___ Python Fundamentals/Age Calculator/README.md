# 🎂 Age Calculator

A beginner-friendly Python project that calculates a user's age based on their Date of Birth (DOB). This project is designed to strengthen Python fundamentals while introducing the `datetime` module from Python's standard library.

---

# 📌 Project Objective

The objective of this project is to learn how to:

- Take user input
- Work with dates
- Use Python's `datetime` module
- Perform basic arithmetic calculations
- Display formatted output in a professional way

This project is built using only beginner-level Python concepts.

---

# 🚀 Features

- Welcome Screen
- User Name Input
- Date of Birth Input
- Automatically Fetch Current Date
- Calculate Age (Years)
- Professional Age Report
- Clean and Readable Output

---

# 🛠️ Technologies Used

- Python 3.x
- VS Code

---

# 📂 Project Structure

```
age_calculator/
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
- Type Casting (`int`)
- Arithmetic Operators
- String Formatting
- f-Strings
- Python Standard Library
- `datetime` Module

---

# ⚙️ Project Workflow

## Step 1 – Import the Required Module

The project begins by importing the `date` class from Python's built-in `datetime` module.

```python
from datetime import date
```

This module is used to access the current system date.

---

## Step 2 – Display Welcome Screen

A welcome screen is displayed to make the application user-friendly.

Example:

```
============================================================
                    AGE CALCULATOR
============================================================
```

---

## Step 3 – Collect User Information

The program asks the user to enter:

- Name
- Birth Day
- Birth Month
- Birth Year

The entered values are stored in variables.

---

## Step 4 – Get Current Date

The program automatically retrieves the current date using:

```python
today = date.today()
```

Then it extracts:

- Current Day
- Current Month
- Current Year

---

## Step 5 – Calculate Age

The age is calculated using the following formula:

```python
age = current_year - birth_year
```

This project calculates age in years only.

---

## Step 6 – Display Age Report

Finally, the program displays a professional report containing:

- User Name
- Date of Birth
- Current Date
- Calculated Age

The output is formatted using f-strings for better readability.

---

# 💻 Sample Output

```
============================================================
                    AGE CALCULATOR
============================================================

Enter Your Name : Muhammad Umair

Enter Birth Day (1-31): 15
Enter Birth Month (1-12): 08
Enter Birth Year : 2005

============================================================
                      AGE REPORT
============================================================

Name          : Muhammad Umair
Date of Birth : 15/08/2005
Current Date  : 09/07/2026
Age           : 21 Years

============================================================
Age Calculated Successfully!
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

- How to import Python modules
- How to use the `datetime` module
- How to get the current system date
- How to perform basic calculations
- How to display professional output using f-strings
- How to organize a beginner-friendly Python project

---

# 🔮 Future Improvements

In future versions, this project can be enhanced by adding:

- Exact Age Calculation (Years, Months, Days)
- Birthday Status Check
- Input Validation
- Multiple User Support
- Functions
- Loops
- File Handling
- GUI using Tkinter

---

# 👨‍💻 Author

**Malik Umair**

BS Computer Science  
University of Management and Technology (UMT), Lahore

---

⭐ If you found this project helpful, don't forget to give this repository a Star.