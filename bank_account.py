class BankAccount:
    # Class attribute
    bank_title = "Copilot National Bank"

    def __init__(self, customer_name, current_balance, minimum_balance):
        self.customer_name = customer_name
        self._current_balance = current_balance      # protected
        self._minimum_balance = minimum_balance      # protected
        self.__account_number = self._generate_account_number()  # private
        self.__routing_number = "091000019"          # private
 
    # Private helper to generate a random account number
    def _generate_account_number(self):
        import random
        return str(random.randint(100000000, 199999999))
 
    # Public getters for private members (masked for security)
    def get_account_number(self):
        return "****" + self.__account_number[-4:]
 
    def get_routing_number(self):
        return "****" + self.__routing_number[-4:]
 
    def deposit(self, amount):
        self._current_balance += amount
        print(f"{self.customer_name} deposited ${amount}. New balance: ${self._current_balance}")

    def withdraw(self, amount):
        if self._current_balance - amount < self._minimum_balance:
            print(f"Withdrawal denied. {self.customer_name}'s balance cannot go below the minimum balance of ${self._minimum_balance}.")
        else:
            self._current_balance -= amount
            print(f"{self.customer_name} withdrew ${amount}. New balance: ${self._current_balance}")

    def print_customer_information(self):
        print("----- Customer Information -----")
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer Name: {self.customer_name}")
        print(f"Account Number: {self.get_account_number()}")
        print(f"Routing Number: {self.get_routing_number()}")
        print(f"Current Balance: ${self._current_balance}")
        print(f"Minimum Balance: ${self._minimum_balance}")
        print("--------------------------------")


# Create at least two instances
account1 = BankAccount("Mahitha Tatineni", 500, 100)
account2 = BankAccount("Jasmine Patil", 1200, 200)

# Test methods
account1.deposit(200)
account1.withdraw(700)
account1.withdraw(300)
account1.print_customer_information()

account2.withdraw(500)
account2.deposit(150)
account2.print_customer_information()
