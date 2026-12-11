from expense import Expense
from file_handler import FileHandler
from utils import Utils

class ExpenseManager:

    # Constructor
    def __init__(self):
        self.expenses = FileHandler.load_expenses()

    # Generate Expense ID
    def generate_expense_id(self):
        return f"EXP{len(self.expenses) + 1:03d}"

    # Add Expense
    def add_expense(self):

        expense_id = self.generate_expense_id()

        title = input("Enter Expense Title: ")

        categories = Utils.display_categories()

        try:
            choice = int(input("Enter Category Number: "))

            if choice < 1 or choice > len(categories):
                print("\nInvalid Category!")
                return

        except ValueError:
            print("\nInvalid Input!")
            return

        category = categories[choice - 1]

        try:
            amount = float(input("Enter Expense Amount: "))

        except ValueError:
            print("\nInvalid Amount!")
            return

        if amount <= 0:
            print("\nAmount must be greater than zero!")
            return

        expense = Expense(
            expense_id,
            title,
            category,
            amount
        )

        self.expenses.append(expense)

        FileHandler.save_expenses(self.expenses)

        print("\nExpense Added Successfully!")

    # View All Expenses
    def view_expenses(self):

        if len(self.expenses) == 0:
            print("\nNo Expenses Found!")
            return

        print("\n" + "=" * 60)
        print("                  ALL EXPENSES")
        print("=" * 60)

        for expense in self.expenses:
            expense.display_expense()

    # Search Expense
    def search_expense(self):

        expense_id = input("Enter Expense ID: ")

        for expense in self.expenses:

            if expense.expense_id == expense_id:

                expense.display_expense()
                return expense

        print("\nExpense Not Found!")
        return None

    # Update Expense
    def update_expense(self):

        expense = self.search_expense()

        if expense is None:
            return

        expense.title = input("Enter New Title: ")

        categories = Utils.display_categories()

        try:
            choice = int(input("Enter Category Number: "))

            if choice < 1 or choice > len(categories):
                print("\nInvalid Category!")
                return

        except ValueError:
            print("\nInvalid Input!")
            return

        expense.category = categories[choice - 1]

        try:
            expense.amount = float(input("Enter New Amount: "))

        except ValueError:
            print("\nInvalid Amount!")
            return

        if expense.amount <= 0:
            print("\nAmount must be greater than zero!")
            return

        FileHandler.save_expenses(self.expenses)

        print("\nExpense Updated Successfully!")

    # Delete Expense
    def delete_expense(self):

        expense = self.search_expense()

        if expense is None:
            return

        self.expenses.remove(expense)

        FileHandler.save_expenses(self.expenses)

        print("\nExpense Deleted Successfully!")

    # Total Expenses
    def total_expense(self):

        if len(self.expenses) == 0:
            print("\nNo Expenses Found!")
            return

        total = sum(expense.amount for expense in self.expenses)

        print("\n" + "=" * 60)
        print(f"Total Expenses : Rs. {total:,.2f}")
        print("=" * 60)

    # Highest Expense
    def highest_expense(self):

        if len(self.expenses) == 0:
            print("\nNo Expenses Found!")
            return

        highest = max(self.expenses, key=lambda expense: expense.amount)

        print("\nHighest Expense")

        highest.display_expense()

    # Lowest Expense
    def lowest_expense(self):

        if len(self.expenses) == 0:
            print("\nNo Expenses Found!")
            return

        lowest = min(self.expenses, key=lambda expense: expense.amount)

        print("\nLowest Expense")

        lowest.display_expense()

    # Export Expenses to CSV
    def export_expenses(self):

        if len(self.expenses) == 0:
            print("\nNo Expenses Found!")
            return

        FileHandler.export_csv(self.expenses)