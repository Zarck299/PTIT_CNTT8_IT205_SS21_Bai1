import logging
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """
    Raised when transaction amount is less than or equal to zero.
    """
    pass
class InsufficientBalanceError(Exception):
    """
    Raised when balance is not enough.
    """
    pass
class Wallet:
    """
    Simulates a MoMo wallet.
    """

    def __init__(self):
        """
        Initialize wallet with zero balance.
        """
        self.balance = 0

    def deposit(self, amount):
        """
        Deposit money into wallet.
        """
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. "
            "Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        """
        Transfer money to another account.
        """
        if amount <= 0:
            raise InvalidAmountError(
                f"Attempted to process {amount} VND."
            )

        if amount > self.balance:
            raise InsufficientBalanceError(
                f"Attempted to transfer "
                f"{amount} VND with balance "
                f"{self.balance} VND."
            )

        if amount >= 10_000_000:
            logging.warning(
                "High value transaction detected: "
                "%s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
        """
        Return current balance.
        """
        return self.balance


def format_currency(amount):
    """
    Format money with commas.
    """
    return f"{amount:,}"


def validate_phone(phone):
    """
    Validate phone number.
    """
    pattern = r"^\d{10}$"

    return bool(re.match(pattern, phone))


def display_menu():
    """
    Display main menu.
    """
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("====================================")


def handle_deposit(wallet):
    """
    Handle deposit operation.
    """
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{format_currency(amount)} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{format_currency(wallet.get_balance())} VND"
            )

            break

        except ValueError:
            logging.error(
                "ValueError: Invalid numeric "
                "input for deposit."
            )

            print(
                "Lỗi: Vui lòng nhập số tiền hợp lệ."
            )

        except InvalidAmountError as error:
            logging.error(
                "InvalidAmountError: %s",
                error
            )

            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )


def handle_transfer(wallet):
    """
    Handle transfer operation.
    """
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not validate_phone(phone):
        print(
            "Lỗi: Số điện thoại phải gồm 10 chữ số."
        )
        return

    try:
        amount = int(
            input(
                "Nhập số tiền cần chuyển: "
            )
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công "
            f"tới số điện thoại {phone}"
        )

        print(
            f"Số tiền đã chuyển: "
            f"{format_currency(amount)} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{format_currency(wallet.get_balance())} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric "
            "input for transfer."
        )

        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError as error:
        logging.error(
            "InvalidAmountError: %s",
            error
        )

        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

    except InsufficientBalanceError as error:
        logging.error(
            "InsufficientBalanceError: %s",
            error
        )

        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{format_currency(wallet.get_balance())} VND"
        )


def handle_balance(wallet):
    """
    Display current balance.
    """
    balance = wallet.get_balance()

    logging.info(
        "Balance checked. Current Balance: %s",
        balance
    )

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{format_currency(balance)} VND"
    )


def main():
    """
    Main program loop.
    """
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        if choice == "1":
            handle_deposit(wallet)

        elif choice == "2":
            handle_transfer(wallet)

        elif choice == "3":
            handle_balance(wallet)

        elif choice == "4":
            logging.info(
                "System shutdown"
            )

            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )
            break
        else:
            print(
                "\nLựa chọn không hợp lệ."
            )
if __name__ == "__main__":
    main()