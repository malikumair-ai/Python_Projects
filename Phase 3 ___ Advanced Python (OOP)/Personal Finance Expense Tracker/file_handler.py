import json
import os
import csv

from expense import Expense


class FileHandler:

    JSON_FILE = "data/expenses.json"
    CSV_FILE = "data/expenses.csv"

    # Save Expenses to JSON
    @staticmethod
    def save_expenses(expenses):

        data = []

        for expense in expenses:

            data.append({
                "expense_id": expense.expense_id,
                "title": expense.title,
                "category": expense.category,
                "amount": expense.amount,
                "date": expense.date
            })

        with open(FileHandler.JSON_FILE, "w") as file:
            json.dump(data, file, indent=4)

    # Load Expenses from JSON
    @staticmethod
    def load_expenses():

        if not os.path.exists(FileHandler.JSON_FILE):
            return []

        try:

            with open(FileHandler.JSON_FILE, "r") as file:
                data = json.load(file)

        except json.JSONDecodeError:
            return []

        expenses = []

        for item in data:

            expense = Expense(
                item["expense_id"],
                item["title"],
                item["category"],
                item["amount"]
            )

            # Restore original date
            expense.date = item["date"]

            expenses.append(expense)

        return expenses

    # Export Expenses to CSV
    @staticmethod
    def export_csv(expenses):

        with open(
            FileHandler.CSV_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Expense ID",
                "Title",
                "Category",
                "Amount",
                "Date"
            ])

            for expense in expenses:

                writer.writerow([
                    expense.expense_id,
                    expense.title,
                    expense.category,
                    expense.amount,
                    expense.date
                ])

        print("\nExpenses Exported Successfully to expenses.csv")