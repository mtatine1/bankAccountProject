# main.py
# Imports both subclasses and runs scenarios with multiple instances

from savings_account import SavingsAccount
from checking_account import CheckingAccount


# ── Create two SavingsAccount instances ──────────────────────────────
savings1 = SavingsAccount("Mahitha Tatineni", 500, 100)
savings2 = SavingsAccount("Jasmine Patil", 1200, 200, interest_rate=0.03)

# ── Create two CheckingAccount instances ─────────────────────────────
checking1 = CheckingAccount("Mahitha Tatineni", 2000, 100)
checking2 = CheckingAccount("Jasmine Patil", 1500, 200, transfer_limit=3)


# ─────────────────────────────────────────────────────────────────────
# Scenario 1: Mahitha opens a checking account and makes transactions
# ─────────────────────────────────────────────────────────────────────
print("=" * 45)
print("  Scenario 1: Mahitha's Checking Account")
print("=" * 45)

checking1.deposit(500)                      # deposits paycheck
checking1.withdraw(300)                     # pays a bill
checking1.transfer(200, checking2)          # sends money to Jasmine
checking1.transfer(100, checking2)          # sends money again
checking1.print_customer_information()


# ─────────────────────────────────────────────────────────────────────
# Scenario 2: Jasmine hits her transfer limit (limit = 3)
# ─────────────────────────────────────────────────────────────────────
print("=" * 45)
print("  Scenario 2: Jasmine's Transfer Limit")
print("=" * 45)

checking2.transfer(100, checking1)          # transfer 1
checking2.transfer(100, checking1)          # transfer 2
checking2.transfer(100, checking1)          # transfer 3 — hits limit
checking2.transfer(100, checking1)          # transfer 4 — should be denied
checking2.print_customer_information()


# ─────────────────────────────────────────────────────────────────────
# Scenario 3: Mahitha grows her savings with interest
# ─────────────────────────────────────────────────────────────────────
print("=" * 45)
print("  Scenario 3: Mahitha's Savings Growth")
print("=" * 45)

savings1.deposit(300)
savings1.apply_interest()    # month 1
savings1.apply_interest()    # month 2
savings1.withdraw(100)
savings1.print_customer_information()


# ─────────────────────────────────────────────────────────────────────
# Scenario 4: Jasmine's savings account
# ─────────────────────────────────────────────────────────────────────
print("=" * 45)
print("  Scenario 4: Jasmine's Savings Account")
print("=" * 45)

savings2.deposit(400)
savings2.apply_interest()
savings2.withdraw(200)
savings2.print_customer_information()
