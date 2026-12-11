# Create Account Class
class Account:
    def __init__(self, account_number, account_holder, pin, balance = 0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.pin = pin
        self.balance = balance


    # Add Deposit Method
    def deposit(self, amount):
        self.balance += amount
        print (f"\nRs. {amount} deposited successfully.")

    # Add Withdraw Method
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

            print (f"\nRs. {amount} withdraw succesffully.")

        else:
            print (f"\nInsufficient Balance!")

    # Display Account Details
    def display_account(self):
        print ('\n' + "=" * 50)
        print ("ACCOUNT DETAILS")
        print ("=" * 50)
        print (f"Account Number : {self.account_number}")
        print (f"Account Holder : {self.account_holder}")
        print (f"Balance : {self.balance}")
        print ("=" * 50)

        