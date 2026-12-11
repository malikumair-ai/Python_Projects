from datetime import datetime


class Expense:

    def __init__(self, expense_id, title, category, amount):

        self.expense_id = expense_id
        self.title = title
        self.category = category
        self.amount = amount
        self.date = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Display Expense Details
    def display_expense(self):

        print("\n" + "=" * 60)
        print("                EXPENSE DETAILS")
        print("=" * 60)
        print(f"Expense ID : {self.expense_id}")
        print(f"Title      : {self.title}")
        print(f"Category   : {self.category}")
        print(f"Amount     : Rs. {self.amount:,.2f}")
        print(f"Date       : {self.date}")
        print("=" * 60)