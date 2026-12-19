# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number  # Protected attribute
        self.owner = owner
        self.__balance = float(opening_balance)  # Private balance
        self.transaction_history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn Rs. {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other_account, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other_account.__balance += amount
        self.transaction_history.append(f"Transferred Rs. {amount:.2f} to {other_account._account_number}")
        other_account.transaction_history.append(f"Received Rs. {amount:.2f}")
        print("Transfer successful.")

    def display(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: Rs. {self.__balance:.2f}")
        print("Interest rate:", self.interest_rate * 100, "%")
        print("Transactions:", self.transaction_history)


accounts = {}

while True:
    print("\n===== BANK MENU =====")
    print("1.Create account  2.Deposit  3.Withdraw  4.Transfer")
    print("5.Display account  6.Update interest rate  7.Total accounts  0.Exit")
    choice = input("Enter choice: ")

    if choice == "0":
        print("Thank you for banking with us.")
        break
    elif choice == "1":
        number = input("Enter 6-12 digit account number: ")
        try:
            if number in accounts:
                print("Account already exists.")
            else:
                owner = input("Account holder name: ")
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, owner, balance)
                print("Account created.")
        except ValueError as error:
            print("Error:", error)
    elif choice in ("2", "3", "5"):
        number = input("Enter account number: ")
        account = accounts.get(number)
        if account is None:
            print("Account not found.")
        elif choice == "2":
            account.deposit(float(input("Deposit amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Withdrawal amount: ")))
        else:
            account.display()
    elif choice == "4":
        source = accounts.get(input("From account number: "))
        target = accounts.get(input("To account number: "))
        if source is None or target is None:
            print("One or both accounts were not found.")
        else:
            source.transfer(target, float(input("Transfer amount: ")))
    elif choice == "6":
        try:
            rate = float(input("New annual interest rate (e.g. 4 for 4%): ")) / 100
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated.")
        except ValueError as error:
            print("Error:", error)
    elif choice == "7":
        print("Total accounts created:", BankAccount.total_accounts)
    else:
        print("Invalid choice.")
