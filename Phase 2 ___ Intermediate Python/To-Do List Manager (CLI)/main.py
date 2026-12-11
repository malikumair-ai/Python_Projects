print ("=" * 50)
print ("To-DO List Manager")
print ("=" * 50)
print ("Organize Your Daily Tasks")
print ("=" * 50)

# Create Task
tasks = []

# Create Functions
# Add Task
def add_task():
    task = input("Enter new task: ")
    tasks.append(task)

    print ("\nTask added successfully!")

# View Tasks
def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks found.")
    else:
        print("\nYour Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

# Update Task
def update_task():
    if len(tasks) == 0:
        print("\nNo tasks found.")
        return
    view_tasks()
    try:
        task_number = int(input("Enter the task number to update: "))
        if 1 <= task_number <= len(tasks):
            new_task = input("Enter the updated task: ")
            tasks[task_number - 1] = new_task
            print("\nTask updated successfully!")
        else:
            print("\nInvalid task number.")
    except ValueError:
        print("\nInvalid input. Please enter a valid task number.")

# Delete Task
def delete_task():
    if len(tasks) == 0:
        print("\nNo tasks found.")
        return
    view_tasks()
    try:
        task_number = int(input("Enter the task number to delete: "))
        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            print(f"\nTask '{deleted_task}' deleted successfully!")
        else:
            print("\nInvalid task number.")
    except ValueError:
        print("\nInvalid input. Please enter a valid task number.")

# Search Task
def search_task():
    if len(tasks) == 0:
        print("\nNo tasks found.")
        return
    search_query = input("Enter the task to search: ").lower()
    found_tasks =False

    for task in tasks:
        if search_query in task.lower():
            print (f"\nTask found: {task}")
            found_tasks = True
            break
    
        if not found_tasks:
            print("\nNo matching tasks found.")

# Count Total Tasks
def count_tasks():
    total_tasks = len(tasks)
    print(f"\nTotal number of tasks: {total_tasks}")


# Main Menu
while True:
    print ("\n" + "=" * 50)
    print ("TO-DO LIST MENU")
    print ("=" * 50)
    print ("1. Add Task")
    print ("2. View Tasks")
    print ("3. Update Task")
    print ("4. Delete Task")
    print ("5. Search Task")
    print ("6. Count Total Tasks")
    print ("7. Exit")
    print ("=" * 50)

    choice = input("Enter your choice (1-7): ")

    # Function Calling 
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        update_task()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        search_task()
    elif choice == '6':
        count_tasks()
    elif choice == '7':
        print ("\n" + "=" * 50)
        print ("Thank you for using the To-DO List Manager!")
        print ("=" * 50)
        print ("Good Bye!")
        print ("=" * 50)
        break
    else:
        print("\nInvalid choice. Please try again.")