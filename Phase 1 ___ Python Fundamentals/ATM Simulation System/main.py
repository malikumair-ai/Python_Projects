print ("=" * 50)
print ("ATM Simulation System")
print ("=" * 50)
print ("Welcome to Python National Bank")
print ("=" * 50)

# Create ATM Account
print ("Please create your ATM account")

name = input("Enter your name: ")
atm_pin = input("Enter your 4-digit ATM PIN: ")
balance = float(input("Enter your initial balance: "))

# Login 
attempts = 3
while attempts > 0:
    entered_pin = input("Enter your ATM PIN to login: ")
    if entered_pin == atm_pin:
        print("\nLogin successful!")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect PIN. You have {attempts} attempts left.")
        else:
            print ("\n Too many incorrect attempts. Your account is Blocked.")

# ATM Main Menu
if entered_pin == atm_pin:
    while True:

        print ("\n" + "=" * 50)
        print("\nATM Main Menu")
        print ("=" * 50)

        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print ("=" * 50)

        choice = input("Enter your choice (1-4): ")

# Check Balance
        if choice == "1":
            print ("\n" + "=" * 50)
            print ("Account Details")
            print ("=" * 50)
            print (f"Name: {name}")
            print (f"Balance: ${balance}")
            print ("=" * 50)

# Deposit Money
        elif choice == "2":
            deposit = float(input("Enter Deposit Amount:"))
            if deposit <= 0:
                print ("Deposit amount must be greater than zero.")
            else:
                balance += deposit
                print ("\nAmount Deposited Successfully!")
                print (f"New Balance: ${balance}")   
            
# Withdraw Money
        elif choice == "3":
            withdraw = float(input("Enter Withdraw Amount:"))
            if withdraw <= 0:
                print ("Withdraw amount must be greater than zero.")
            elif withdraw > balance:
                print ("Insufficient balance.")
            else:
                balance -= withdraw
                print ("\nAmount Withdrawn Successfully!")
                print (f"New Balance: ${balance}")

# Exit
        elif choice == "4":
            print ("=" * 50)
            print ("Thank you for using Python National Bank ATM!")
            print ("=" * 50)
            print (f"Goodbye, {name}!")
            print ("Visit again!")
            print ("=" * 50)

            break

# Invalid Choice
        else:
            print ("Invalid Choice!")
            print ("Please select a valid option (1-4).")