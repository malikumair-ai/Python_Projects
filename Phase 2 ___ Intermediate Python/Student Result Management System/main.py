print("=" * 60)
print("         STUDENT RESULT MANAGEMENT SYSTEM")
print("=" * 60)
print("      Manage Student Results Efficiently")
print("=" * 60)

# Student Database
students = []


# ---------------- Grade Function ----------------
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# ---------------- Add Student ----------------
def add_student():

    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    try:
        artificial_intelligence = float(input("Artificial Intelligence Marks: "))
        machine_learning = float(input("Machine Learning Marks: "))
        cloud_computing = float(input("Cloud Computing Marks: "))

    except ValueError:
        print("\nInvalid Input! Please enter numeric marks.")
        return

    total = artificial_intelligence + machine_learning + cloud_computing
    average = total / 3
    percentage = (total / 300) * 100
    grade = calculate_grade(percentage)

    student = {
        "id": student_id,
        "name": name,
        "artificial_intelligence": artificial_intelligence,
        "machine_learning": machine_learning,
        "cloud_computing": cloud_computing,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

    print("\nStudent Added Successfully!")


# ---------------- View Students ----------------
def view_students():

    if len(students) == 0:
        print("\nNo Student Records Found.")
        return

    print("\n" + "=" * 60)
    print("               STUDENT RECORDS")
    print("=" * 60)

    for student in students:

        print(f"Student ID                : {student['id']}")
        print(f"Student Name              : {student['name']}")
        print(f"Artificial Intelligence   : {student['artificial_intelligence']}")
        print(f"Machine Learning          : {student['machine_learning']}")
        print(f"Cloud Computing           : {student['cloud_computing']}")
        print(f"Total Marks               : {student['total']}")
        print(f"Average                   : {student['average']:.2f}")
        print(f"Percentage                : {student['percentage']:.2f}%")
        print(f"Grade                     : {student['grade']}")
        print("-" * 60)


# ---------------- Search Student ----------------
def search_student():

    if len(students) == 0:
        print("\nNo Student Records Found.")
        return

    student_id = input("Enter Student ID to Search: ")

    for student in students:

        if student["id"] == student_id:

            print("\n" + "=" * 60)
            print("              STUDENT RESULT CARD")
            print("=" * 60)

            print(f"Student ID                : {student['id']}")
            print(f"Student Name              : {student['name']}")
            print(f"Artificial Intelligence   : {student['artificial_intelligence']}")
            print(f"Machine Learning          : {student['machine_learning']}")
            print(f"Cloud Computing           : {student['cloud_computing']}")
            print(f"Total Marks               : {student['total']}")
            print(f"Average                   : {student['average']:.2f}")
            print(f"Percentage                : {student['percentage']:.2f}%")
            print(f"Grade                     : {student['grade']}")

            print("=" * 60)

            return

    print("\nStudent Not Found!")


# ---------------- Update Student ----------------
def update_student():

    if len(students) == 0:
        print("\nNo Student Records Found.")
        return

    student_id = input("Enter Student ID to Update: ")

    for student in students:

        if student["id"] == student_id:

            student["name"] = input("Enter New Student Name: ")

            try:

                student["artificial_intelligence"] = float(input("Artificial Intelligence Marks: "))
                student["machine_learning"] = float(input("Machine Learning Marks: "))
                student["cloud_computing"] = float(input("Cloud Computing Marks: "))

            except ValueError:

                print("\nInvalid Input!")
                return

            student["total"] = (
                student["artificial_intelligence"] +
                student["machine_learning"] +
                student["cloud_computing"]
            )

            student["average"] = student["total"] / 3
            student["percentage"] = (student["total"] / 300) * 100
            student["grade"] = calculate_grade(student["percentage"])

            print("\nStudent Record Updated Successfully!")

            return

    print("\nStudent Not Found!")


# ---------------- Delete Student ----------------
def delete_student():

    if len(students) == 0:
        print("\nNo Student Records Found.")
        return

    student_id = input("Enter Student ID to Delete: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            print("\nStudent Record Deleted Successfully!")

            return

    print("\nStudent Not Found!")


# ---------------- Count Students ----------------
def count_students():

    print(f"\nTotal Students : {len(students)}")


# ---------------- Main Menu ----------------
while True:

    print("\n" + "=" * 60)
    print("         STUDENT RESULT MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Count Students")
    print("7. Exit")
    print("=" * 60)

    choice = input("Enter Your Choice (1-7): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        count_students()

    elif choice == "7":

        print("\n" + "=" * 60)
        print("THANK YOU FOR USING STUDENT RESULT MANAGEMENT SYSTEM")
        print("=" * 60)
        print("Good Bye! Have a Nice Day 😊")
        print("=" * 60)

        break

    else:
        print("\nInvalid Choice! Please Try Again.")