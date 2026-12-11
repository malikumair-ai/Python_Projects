print ("=" *50)
print ("Python Calculator App")
print ("=" *50)
print ("Perform Mathematical Operations")
print ("=" *50)

# Functions
def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    return num1 / num2

def modulus(num1, num2):
    return num1 % num2

def power(num1, num2):
    return num1 ** num2

def square_root(num):
    if num < 0:
        return "Error: Cannot calculate square root of a negative number."
    return num ** 0.5

def percentage(obtained, total):
    if total == 0:
        return "Error: Total cannot be zero."
    return (obtained / total) * 100

# Main Menu
while True:
    print ("=" *50)
    print ("Calculator Menu")
    print ("=" *50)
    print ("1. Add")
    print ("2. Subtract")
    print ("3. Multiply")
    print ("4. Divide")
    print ("5. Modulus")
    print ("6. Power")
    print ("7. Square Root")
    print ("8. Percentage")
    print ("9. Exit")
    print ("=" *50)

    choice = input("Enter your choice (1-9): ")

# Get User Input
    if choice in ['1', '2', '3', '4', '5', '6']:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            continue

    # Square Root Input
    elif choice == '7':
        try:
            num = float(input("Enter a number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

    # Percentage Input
    elif choice == '8':
        try:
            obtained = float(input("Enter obtained marks: "))
            total = float(input("Enter total marks: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            continue

    # Exit
    elif choice == '9':
        print ("\nThank You for Using Python Calculator!")
        break

    # Invalid Choice
    else:
        print("Invalid choice. Please select a valid option.")
        continue

    # Perform Calculations
    if choice == '1':
        result = add(num1, num2)
        print(f"Result: {num1} + {num2} = {result}")

    elif choice == '2':
        result = subtract(num1, num2)
        print(f"Result: {num1} - {num2} = {result}")

    elif choice == '3':
        result = multiply(num1, num2)
        print(f"Result: {num1} * {num2} = {result}")

    elif choice == '4':
        result = divide(num1, num2)
        print(f"Result: {num1} / {num2} = {result}")

    elif choice == '5':
        result = modulus(num1, num2)
        print(f"Result: {num1} % {num2} = {result}")

    elif choice == '6':
        result = power(num1, num2)
        print(f"Result: {num1} ^ {num2} = {result}")

    elif choice == '7':
        result = square_root(num)
        print(f"Result: √{num} = {result}")

    elif choice == '8':
        result = percentage(obtained, total)
        print(f"Result: Percentage = {result:.2f}%")