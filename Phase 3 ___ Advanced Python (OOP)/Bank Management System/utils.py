class Utils:

    @staticmethod
    def print_header(title):

        print("\n" + "=" * 60)
        print(title.center(60))
        print("=" * 60)

    @staticmethod
    def print_success(message):

        print(f"\n✅ {message}")

    @staticmethod
    def print_error(message):

        print(f"\n❌ {message}")

    @staticmethod
    def validate_pin(pin):

        return pin.isdigit() and len(pin) == 4

    @staticmethod
    def validate_amount(amount):

        return amount > 0