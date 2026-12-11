from bank import Bank
from utils import Utils


def main():

    bank = Bank()

    while True:

        Utils.print_header("BANK MANAGEMENT SYSTEM")

        print("1. Create Account")
        print("2. View All Accounts")
        print("3. Search Account")
        print("4. Deposit Money")
        print("5. Withdraw Money")
        print("6. Transfer Money")
        print("7. Delete Account")
        print("8. Count Accounts")
        print("9. Exit")

        print("=" * 60)

        choice = input("Enter Your Choice (1-9): ")

        if choice == "1":
            bank.create_account()

        elif choice == "2":
            bank.view_accounts()

        elif choice == "3":
            bank.search_account()

        elif choice == "4":
            bank.deposit_money()

        elif choice == "5":
            bank.withdraw_money()

        elif choice == "6":
            bank.transfer_money()

        elif choice == "7":
            bank.delete_account()

        elif choice == "8":
            bank.count_accounts()

        elif choice == "9":

            Utils.print_success(
                "Thank You For Using Bank Management System!"
            )

            break

        else:

            Utils.print_error("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()