# Import Module
from datetime import date

print ("=" * 50)
print ("Age Calculator")
print ("=" * 50)
print ("Calculate your Age in Seconds")
print ("=" * 50)

# User Information
name = input("Enter your name: ")
birth_day = int(input("Enter your birth day (1-31): "))
birth_month = int(input("Enter your birth month (1-12): "))
birth_year = int(input("Enter your birth year: "))

# Get Current Date
today = date.today()

current_day = today.day
current_month = today.month
current_year = today.year

# Calculate Age
age = current_year - birth_year

# Display Age
print ("=" * 50)
print ('Age Report')
print ("=" * 50)

print(f"Name: {name}")
print(f"Date of Birth: {birth_day:02d}/{birth_month:02d}/{birth_year}")
print(f"Current Date: {current_day:02d}/{current_month:02d}/{current_year}")
print(f"Age: {age} years")

print ("=" * 50)
print ("Thank you for using the Age Calculator!")
print ("=" * 50)