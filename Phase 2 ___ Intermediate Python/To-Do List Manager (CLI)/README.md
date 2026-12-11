# 📝 To-Do List Manager

A professional command-line To-Do List Manager built using Python. This application allows users to manage daily tasks efficiently by adding, viewing, updating, deleting, searching, and counting tasks through a simple menu-driven interface.

---

# 📌 Project Objective

The objective of this project is to learn how to build a CRUD (Create, Read, Update, Delete) application using Python functions and lists. It also helps in understanding modular programming and user interaction through the command line.

---

# 🚀 Features

- Professional Welcome Screen
- Menu-Driven Interface
- Add New Task
- View All Tasks
- Update Existing Task
- Delete Task
- Search Task
- Count Total Tasks
- Input Validation
- Professional Exit Message

---

# 🛠️ Technologies Used

- Python 3.x
- VS Code

---

# 📂 Project Structure

```
todo_list_manager/
│
├── main.py
├── README.md
└── .gitignore
```

---

# 📖 Concepts Used

- Functions
- Lists
- Variables
- Input and Output
- if-elif-else Statements
- for Loop
- while Loop
- Exception Handling (try-except)
- List Methods (`append()`, `pop()`)
- enumerate()
- String Methods (`lower()`)
- f-Strings

---

# ⚙️ Project Workflow

## Step 1 – Display Welcome Screen

The application starts with a professional welcome screen.

Example:

```
============================================================
                TO-DO LIST MANAGER
============================================================
```

---

## Step 2 – Create Task List

An empty list is created to store all user tasks.

```python
tasks = []
```

---

## Step 3 – Create Functions

Separate functions are created for each operation.

Functions included:

- add_task()
- view_tasks()
- update_task()
- delete_task()
- search_task()
- count_tasks()

Each function performs a specific task, making the code clean and reusable.

---

## Step 4 – Display Menu

The application displays the following menu:

```
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Count Total Tasks
7. Exit
```

The user selects an option to perform the desired operation.

---

## Step 5 – Call Functions

Based on the user's choice, the corresponding function is called.

Examples:

- Option 1 → Add Task
- Option 2 → View Tasks
- Option 3 → Update Task
- Option 4 → Delete Task
- Option 5 → Search Task
- Option 6 → Count Tasks
- Option 7 → Exit

---

## Step 6 – Update Task

The application displays all available tasks and allows the user to update any task by entering its task number.

---

## Step 7 – Delete Task

The user selects a task number, and the selected task is removed from the list.

---

## Step 8 – Search Task

The user enters a keyword, and the application searches for matching tasks.

The search is case-insensitive for a better user experience.

---

## Step 9 – Count Tasks

The application displays the total number of tasks currently stored in the list.

---

## Step 10 – Exit

The user can safely exit the application.

A professional thank-you message is displayed before closing the program.

---

# 💻 Sample Output

```
============================================================
                TO-DO LIST MANAGER
============================================================

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Count Total Tasks
7. Exit

Enter Your Choice: 1

Enter New Task:
Complete Python Assignment

Task Added Successfully!

============================================================

Your Tasks

1. Complete Python Assignment
2. Study Data Structures
3. Practice LeetCode Problems
4. Update GitHub Portfolio

============================================================

Total Tasks: 4

============================================================

THANK YOU FOR USING TO-DO LIST MANAGER

Good Bye! Stay Productive 😊
============================================================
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

- How CRUD applications work
- How to create reusable functions
- How to use Python lists effectively
- How to update and delete list items
- How to search data in a list
- How to count list elements
- How to build menu-driven applications
- How to write clean and modular code

---

# 🔮 Future Improvements

Future versions of this project can include:

- Mark Task as Completed
- Task Priority (High, Medium, Low)
- Due Date Management
- Save Tasks to File
- Load Tasks from File
- Task Categories
- SQLite Database Integration
- GUI using Tkinter
- Web Version using Flask or Django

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