from bank_account import BankAccount


class CheckingAccount(BankAccount):
    """Checking account that inherits from BankAccount and limits transfers per month."""

    DEFAULT_TRANSFER_LIMIT = 5  # max transfers allowed per month

    def __init__(self, customer_name, current_balance, minimum_balance, transfer_limit=None):
        super().__init__(customer_name, current_balance, minimum_balance)
        self.__transfer_limit = transfer_limit if transfer_limit is not None else self.DEFAULT_TRANSFER_LIMIT
        self.__transfers_used = 0  # private counter

    def transfer(self, amount, target_account):
        """Transfer funds to another BankAccount. Subject to monthly transfer limit."""
        if self.__transfers_used >= self.__transfer_limit:
            print(f"Transfer denied. {self.customer_name} has reached the monthly transfer limit of {self.__transfer_limit}.")
            return

        if self._current_balance - amount < self._minimum_balance:
            print(f"Transfer denied. {self.customer_name}'s balance cannot go below the minimum balance of ${self._minimum_balance}.")
            return

        self._current_balance -= amount
        target_account._current_balance += amount
        self.__transfers_used += 1
        print(f"{self.customer_name} transferred ${amount} to {target_account.customer_name}. "
              f"New balance: ${self._current_balance}. "
              f"({self.__transfers_used}/{self.__transfer_limit} transfers used this month)")

    def reset_monthly_transfers(self):
        """Reset the transfer counter at the start of a new month."""
        self.__transfers_used = 0
        print(f"{self.customer_name}'s monthly transfer count has been reset.")

    def get_transfers_remaining(self):
        return self.__transfer_limit - self.__transfers_used

    def print_customer_information(self):
        super().print_customer_information()
        print(f"Account Type: Checking")
        print(f"Transfers Remaining This Month: {self.get_transfers_remaining()}/{self.__transfer_limit}")
        print("--------------------------------")
