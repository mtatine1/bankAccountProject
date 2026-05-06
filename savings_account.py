from bank_account import BankAccount


class SavingsAccount(BankAccount):
    """Savings account that inherits from BankAccount and adds interest functionality."""

    DEFAULT_INTEREST_RATE = 0.045  # 4.5% annual

    def __init__(self, customer_name, current_balance, minimum_balance, interest_rate=None):
        super().__init__(customer_name, current_balance, minimum_balance)
        self.__interest_rate = interest_rate if interest_rate is not None else self.DEFAULT_INTEREST_RATE
        self.__total_interest_earned = 0.0  # private

    def apply_interest(self):
        """Apply interest to the current balance."""
        interest = round(self._current_balance * self.__interest_rate, 2)
        self.__total_interest_earned += interest
        self._current_balance += interest
        print(f"Interest of ${interest} applied to {self.customer_name}'s account. New balance: ${self._current_balance:.2f}")

    def get_interest_rate(self):
        return self.__interest_rate

    def get_total_interest_earned(self):
        return self.__total_interest_earned

    def print_customer_information(self):
        super().print_customer_information()
        print(f"Account Type: Savings")
        print(f"Interest Rate: {self.__interest_rate * 100:.2f}%")
        print(f"Total Interest Earned: ${self.__total_interest_earned:.2f}")
        print("--------------------------------")
