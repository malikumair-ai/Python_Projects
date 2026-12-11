print ("=" * 50)
print ("Student Information System")
print ("=" * 50)
print ("Please Enter Student Information")
print ("=" * 50)

# Student Information
student_name = input("Enter Student Name: ")
roll_number = input ("Enter Roll Number: ")
age = int (input ("Enter Age: "))
program = input ("Enter Program: ")
semester = input ("Enter Semester: ")
university = input ("Enter University: ")
city = input ("Enter City: ")

# Subject Names
print ("\n Enter Subject Names")
subject1 = input ("Enter Subject 1: ")
subject2 = input ("Enter Subject 2: ")
subject3 = input ("Enter Subject 3: ")
subject4 = input ("Enter Subject 4: ")
subject5 = input ("Enter Subject 5: ")

# Subject Marks
print ("\n Enter Subject Marks")
marks1 = float (input (f"Enter Marks for {subject1}: "))
marks2 = float (input (f"Enter Marks for {subject2}: "))
marks3 = float (input (f"Enter Marks for {subject3}: "))
marks4 = float (input (f"Enter Marks for {subject4}: "))
marks5 = float (input (f"Enter Marks for {subject5}: "))

# Calculate Total Marks and Percentage
total_marks = 500
obtained_marks = marks1 + marks2 + marks3 + marks4 + marks5
percentage = (obtained_marks / total_marks) * 100

# Display Student Information
print ("\n" + "=" * 50)
print ("Student Information")
print ("=" * 50)

print (f"Student Name: {student_name}")
print (f"Roll Number: {roll_number}")
print (f"Age: {age}")
print (f"Program: {program}")
print (f"Semester: {semester}")
print (f"University: {university}")
print (f"City: {city}")

print ("\n" + "=" * 50)
print ("Subject and Marks")
print ("=" * 50)

print (f"{subject1:<25}: {marks1}")
print (f"{subject2:<25}: {marks2}")
print (f"{subject3:<25}: {marks3}")
print (f"{subject4:<25}: {marks4}")
print (f"{subject5:<25}: {marks5}")

print ("\n" + "=" * 50)
print ("Total Marks: ", total_marks)
print ("Obtained Marks: ", obtained_marks)
print (f"Percentage: {percentage:.2f}%")

print ("\n" + "=" * 50)
print ("Student Report Generated Successfully")
print ("=" * 50)