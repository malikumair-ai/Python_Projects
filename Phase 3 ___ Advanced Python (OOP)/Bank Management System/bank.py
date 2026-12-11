from account import Account
from file_handler import FileHandler


class Bank:

    def __init__(self):
        self.accounts = FileHandler.load_accounts()

    # ---------------- Find Account ----------------
    def find_account(self, account_number):

        for account in self.accounts:

            if account.account_number == account_number:
                return account

        return None

    # ---------------- Create Account ----------------
    def create_account(self):

        account_number = input("Enter Account Number: ")

        if self.find_account(account_number):
            print("\nAccount Number Already Exists!")
            return

        account_holder = input("Enter Account Holder Name: ")

        pin = input("Set 4-Digit PIN: ")

        if not pin.isdigit() or len(pin) != 4:
            print("\nPIN must contain exactly 4 digits!")
            return

        try:
            balance = float(input("Enter Initial Balance: "))

        except ValueError:
            print("\nInvalid Balance!")
            return

        if balance < 0:
            print("\nBalance cannot be negative!")
            return

        account = Account(
            account_number,
            account_holder,
            pin,
            balance
        )

        self.accounts.append(account)

        FileHandler.save_accounts(self.accounts)

        print("\nAccount Created Successfully!")

    # ---------------- View Accounts ----------------
    def view_accounts(self):

        if len(self.accounts) == 0:
            print("\nNo Accounts Found!")
            return

        print("\n" + "=" * 60)
        print("                ALL ACCOUNTS")
        print("=" * 60)

        for account in self.accounts:
            account.display_account()

    # ---------------- Search Account ----------------
    def search_account(self):

        account_number = input("Enter Account Number: ")

        account = self.find_account(account_number)

        if account:

            account.display_account()

            return account

        print("\nAccount Not Found!")

        return None

    # ---------------- Deposit Money ----------------
    def deposit_money(self):

        account = self.search_account()

        if account is None:
            return

        try:
            amount = float(input("Enter Deposit Amount: "))

        except ValueError:
            print("\nInvalid Amount!")
            return

        if amount <= 0:
            print("\nAmount must be greater than zero!")
            return

        account.deposit(amount)

        FileHandler.save_accounts(self.accounts)

        print("\nTransaction Completed Successfully!")

        # ---------------- Withdraw Money ----------------
    def withdraw_money(self):

        account = self.search_account()

        if account is None:
            return

        pin = input("Enter Your 4-Digit PIN: ")

        if account.pin != pin:
            print("\nIncorrect PIN!")
            return

        try:
            amount = float(input("Enter Withdraw Amount: "))

        except ValueError:
            print("\nInvalid Amount!")
            return

        if amount <= 0:
            print("\nAmount must be greater than zero!")
            return

        if amount > account.balance:
            print("\nInsufficient Balance!")
            return

        account.withdraw(amount)

        FileHandler.save_accounts(self.accounts)

        print("\nTransaction Completed Successfully!")

    # ---------------- Delete Account ----------------
    def delete_account(self):

        account = self.search_account()

        if account is None:
            return

        confirm = input(
            "\nAre you sure you want to delete this account? (yes/no): "
        ).lower()

        if confirm == "yes":

            self.accounts.remove(account)

            FileHandler.save_accounts(self.accounts)

            print("\nAccount Deleted Successfully!")

        else:

            print("\nDelete Operation Cancelled!")

    # ---------------- Count Accounts ----------------
    def count_accounts(self):

        print("\n" + "=" * 60)
        print("               BANK SUMMARY")
        print("=" * 60)
        print(f"Total Accounts : {len(self.accounts)}")
        print("=" * 60)

    # ---------------- Transfer Money ----------------
    def transfer_money(self):

        print("\nSender Account")

        sender = self.search_account()

        if sender is None:
            return

        receiver_account_number = input(
            "\nEnter Receiver Account Number: "
        )

        if sender.account_number == receiver_account_number:

            print("\nCannot transfer to the same account!")
            return

        receiver = self.find_account(receiver_account_number)

        if receiver is None:

            print("\nReceiver Account Not Found!")
            return

        pin = input("Enter Your 4-Digit PIN: ")

        if sender.pin != pin:

            print("\nIncorrect PIN!")
            return

        try:

            amount = float(input("Enter Transfer Amount: "))

        except ValueError:

            print("\nInvalid Amount!")
            return

        if amount <= 0:

            print("\nAmount must be greater than zero!")
            return

        if amount > sender.balance:

            print("\nInsufficient Balance!")
            return

        sender.balance -= amount
        receiver.balance += amount

        FileHandler.save_accounts(self.accounts)

        print("\nMoney Transferred Successfully!")

        print("\nUpdated Sender Account")
        sender.display_account()

        print("\nUpdated Receiver Account")
        receiver.display_account()