import json
import os

from account import Account


class FileHandler:

    FILE_NAME = "data/accounts.json"

    @staticmethod
    def save_accounts(accounts):
        """
        Save all account objects into a JSON file.
        """

        data = []

        for account in accounts:

            data.append({
                "account_number": account.account_number,
                "account_holder": account.account_holder,
                "pin": account.pin,
                "balance": account.balance
            })

        with open(FileHandler.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load_accounts():
        """
        Load account objects from JSON file.
        """

        if not os.path.exists(FileHandler.FILE_NAME):
            return []

        try:

            with open(FileHandler.FILE_NAME, "r") as file:

                data = json.load(file)

        except json.JSONDecodeError:
            return []

        accounts = []

        for item in data:

            account = Account(
                item["account_number"],
                item["account_holder"],
                item["pin"],
                item["balance"]
            )

            accounts.append(account)

        return accounts