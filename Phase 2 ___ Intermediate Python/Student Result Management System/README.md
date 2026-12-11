# 🎓 Student Result Management System

A professional Command-Line Interface (CLI) application built with Python to manage student academic records. This project allows users to add, view, search, update, delete, and count student records while automatically calculating total marks, average, percentage, and grades.

---

# 📌 Project Objective

The objective of this project is to practice Python programming by building a real-world CRUD (Create, Read, Update, Delete) application. It demonstrates how to manage data using lists and dictionaries while applying modular programming through functions.

---

# 🚀 Features

- ➕ Add Student Record
- 📋 View All Students
- 🔍 Search Student by ID
- ✏️ Update Student Record
- 🗑️ Delete Student Record
- 📊 Calculate Total Marks
- 📈 Calculate Average Marks
- 📉 Calculate Percentage
- 🏆 Automatically Assign Grade
- 👨‍🎓 Count Total Students
- 📱 Menu-Driven Interface
- ⚠️ Input Validation using `try-except`
- 🎯 Professional Console Output

---

# 🛠️ Technologies Used

- Python 3.x
- Visual Studio Code (VS Code)

---

# 📂 Project Structure

```
student_result_management_system/
│
├── main.py
├── README.md
└── .gitignore
```

---

# 📖 Concepts Used

This project covers the following Python concepts:

- Functions
- Function Parameters
- Return Statement
- Lists
- Dictionaries
- Variables
- User Input
- if-elif-else Statements
- for Loop
- while Loop
- Exception Handling (`try-except`)
- CRUD Operations
- Dictionary Operations
- List Operations
- String Formatting (f-Strings)

---

# 📚 Subjects

The application calculates results for the following subjects:

- Artificial Intelligence
- Machine Learning
- Cloud Computing

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The application starts with a professional welcome message.

---

## Step 2 – Create Student Database

An empty list is created to store all student records.

```python
students = []
```

---

## Step 3 – Calculate Grade

The application automatically assigns grades based on the student's percentage.

| Percentage | Grade |
|------------|-------|
| 90 – 100 | A+ |
| 80 – 89 | A |
| 70 – 79 | B |
| 60 – 69 | C |
| 50 – 59 | D |
| Below 50 | F |

---

## Step 4 – Add Student

The user enters:

- Student ID
- Student Name
- Artificial Intelligence Marks
- Machine Learning Marks
- Cloud Computing Marks

The system automatically calculates:

- Total Marks
- Average
- Percentage
- Grade

---

## Step 5 – View Students

Displays complete information of all students including:

- Student ID
- Name
- Subject Marks
- Total Marks
- Average
- Percentage
- Grade

---

## Step 6 – Search Student

Search a student using the Student ID.

If the record exists, a complete result card is displayed.

---

## Step 7 – Update Student

Allows updating:

- Student Name
- Subject Marks

The application automatically recalculates:

- Total
- Average
- Percentage
- Grade

---

## Step 8 – Delete Student

Deletes a student record using the Student ID.

---

## Step 9 – Count Students

Displays the total number of students currently stored in the system.

---

## Step 10 – Exit

Safely closes the application with a professional thank-you message.

---

# 💻 Sample Output

```
============================================================
         STUDENT RESULT MANAGEMENT SYSTEM
============================================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Count Students
7. Exit

Enter Your Choice: 1

Enter Student ID: 101
Enter Student Name: Muhammad Umair

Artificial Intelligence Marks: 90
Machine Learning Marks: 85
Cloud Computing Marks: 95

Student Added Successfully!
```

---

# ▶️ How to Run

### 1. Clone the Repository

```bash
git clone <repository-link>
```

### 2. Open Project Folder

```bash
cd student_result_management_system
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
- How to create reusable functions
- How to calculate totals, averages, and percentages
- How to implement automatic grade calculation
- How to search, update, and delete records
- How to build menu-driven CLI applications
- How to perform input validation using `try-except`
- How to write clean and modular Python code

---

# 🔮 Future Improvements

Future versions of this project can include:

- 💾 Save Records in JSON File
- 📂 Load Student Records Automatically
- 🗄️ SQLite/MySQL Database Integration
- 📊 Topper Student Report
- 📈 Highest, Lowest & Average Marks Report
- 📑 Export Result to PDF
- 📄 Export Data to CSV
- 🔍 Search by Student Name
- 🎯 Pass/Fail Status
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

If you found this project helpful, consider giving the repository a **Star ⭐** on GitHub.