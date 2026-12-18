# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application

class BankAccount:
    """Represents a bank account with encapsulation and class-level metadata."""

    total_accounts = 0
    interest_rate = 4.5  # Annual percentage rate

    def __init__(self, account_number: str, owner: str, initial_balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number. Must be 6-12 alphanumeric characters.")
        self._account_number = account_number  # Protected
        self.owner = owner
        self.__balance = float(initial_balance)  # Private
        self.history = [f"Account opened with balance: Rs.{self.__balance:,.2f}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:,.2f} | Balance: Rs.{self.__balance:,.2f}")
        print(f"Deposited Rs.{amount:,.2f} into {self._account_number}.")

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print(f"Overdraft protection triggered! Available balance: Rs.{self.__balance:,.2f}")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:,.2f} | Balance: Rs.{self.__balance:,.2f}")
        print(f"Withdrew Rs.{amount:,.2f} from {self._account_number}.")
        return True

    def transfer(self, target: "BankAccount", amount: float) -> None:
        if self.withdraw(amount):
            target.deposit(amount)
            self.history.append(f"Transferred Rs.{amount:,.2f} to {target._account_number}")
            target.history.append(f"Received Rs.{amount:,.2f} from {self._account_number}")
            print("Transfer complete.")

    def show_statement(self) -> None:
        print(f"\n--- Statement: {self._account_number} ({self.owner}) ---")
        for entry in self.history:
            print("  -", entry)
        print(f"Current Balance: Rs.{self.__balance:,.2f} | Interest Rate: {self.interest_rate}%")

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return
        cls.interest_rate = new_rate
        print(f"Bank interest rate updated to {cls.interest_rate}%.")

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isalnum() and 6 <= len(acc_no) <= 12


def main():
    accounts = {
        "ACC1001": BankAccount("ACC1001", "Himanshu Kumar", 15000.0),
        "ACC1002": BankAccount("ACC1002", "Aarav Verma", 8000.0),
    }

    while True:
        print("\n" + "=" * 50)
        print(f"  MULTI-ACCOUNT BANKING (Total: {BankAccount.total_accounts}, Rate: {BankAccount.interest_rate}%)")
        print("=" * 50)
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Between Accounts")
        print("5. View Account Statement")
        print("6. Update Bank Interest Rate")
        print("7. Exit")

        choice = input("Select option (1-7): ").strip()
        if choice == "1":
            acc_no = input("Account Number (6-12 alphanumeric): ").strip()
            owner = input("Owner Name: ").strip()
            bal = float(input("Initial Balance: "))
            try:
                accounts[acc_no] = BankAccount(acc_no, owner, bal)
                print(f"Account {acc_no} created successfully.")
            except ValueError as e:
                print(f"Error: {e}")
        elif choice == "2":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].deposit(float(input("Amount: ")))
            else:
                print("Account not found.")
        elif choice == "3":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].withdraw(float(input("Amount: ")))
            else:
                print("Account not found.")
        elif choice == "4":
            src = input("From Account: ").strip()
            dst = input("To Account  : ").strip()
            if src in accounts and dst in accounts:
                accounts[src].transfer(accounts[dst], float(input("Amount: ")))
            else:
                print("One or both accounts not found.")
        elif choice == "5":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].show_statement()
            else:
                print("Account not found.")
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New Interest Rate (%): ")))
        elif choice == "7":
            print("Exiting banking application.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
