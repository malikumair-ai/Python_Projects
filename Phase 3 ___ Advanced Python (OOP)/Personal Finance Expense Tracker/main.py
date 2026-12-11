from expense_manager import ExpenseManager
from utils import Utils


def main():

    manager = ExpenseManager()

    while True:

        Utils.print_header("PERSONAL FINANCE & EXPENSE TRACKER")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Total Expenses")
        print("7. Highest Expense")
        print("8. Lowest Expense")
        print("9. Export Expenses to CSV")
        print("10. Exit")

        print("=" * 60)

        choice = input("Enter Your Choice (1-10): ")

        if choice == "1":
            manager.add_expense()

        elif choice == "2":
            manager.view_expenses()

        elif choice == "3":
            manager.search_expense()

        elif choice == "4":
            manager.update_expense()

        elif choice == "5":
            manager.delete_expense()

        elif choice == "6":
            manager.total_expense()

        elif choice == "7":
            manager.highest_expense()

        elif choice == "8":
            manager.lowest_expense()

        elif choice == "9":
            manager.export_expenses()

        elif choice == "10":

            Utils.print_success(
                "Thank You For Using Personal Finance & Expense Tracker!"
            )

            break

        else:

            Utils.print_error(
                "Invalid Choice! Please Try Again."
            )

        Utils.pause()


if __name__ == "__main__":
    main()