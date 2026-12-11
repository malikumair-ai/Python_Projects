class Utils:

    # Print Header
    @staticmethod
    def print_header(title):

        print("\n" + "=" * 60)
        print(title.center(60))
        print("=" * 60)

    # Print Success Message
    @staticmethod
    def print_success(message):

        print(f"\n✅ {message}")

    # Print Error Message
    @staticmethod
    def print_error(message):

        print(f"\n❌ {message}")

    # Validate Amount
    @staticmethod
    def validate_amount(amount):

        return amount > 0

    # Pause Program
    @staticmethod
    def pause():

        input("\nPress Enter to Continue...")

    # Display Categories
    @staticmethod
    def display_categories():

        categories = [
            "Food",
            "Transport",
            "Shopping",
            "Education",
            "Healthcare",
            "Entertainment",
            "Bills",
            "Rent",
            "Other"
        ]

        print("\nExpense Categories\n")

        for index, category in enumerate(categories, start=1):
            print(f"{index}. {category}")

        return categories