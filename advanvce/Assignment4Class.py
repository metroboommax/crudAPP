import getpass
from datetime import datetime

class Account:
    def __init__(self, owner, pin, balance=0.0):
        self.owner = owner
        self._pin = str(pin)
        self.balance = float(balance)
        self.transactions = []  # list of (datetime, type, amount, balance, note)

    def check_pin(self, pin):
        return str(pin) == self._pin

    def _record(self, ttype, amount, note=""):
        self.transactions.append((datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                  ttype, float(amount), float(self.balance), note))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self._record("Deposit", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self._record("Withdrawal", amount)

    def pay_utility(self, utility_name, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds to pay utility.")
        self.balance -= amount
        self._record("Utility", amount, note=utility_name)

    def get_balance(self):
        return self.balance

    def get_statement(self, last_n=None):
        items = self.transactions if last_n is None else self.transactions[-last_n:]
        return items

def authenticate(account, max_attempts=3):
    attempts = 0
    while attempts < max_attempts:
        # getpass hides input on console
        pin = getpass.getpass("Enter your PIN: ")
        if account.check_pin(pin):
            return True
        attempts += 1
        print(f"Invalid PIN. Attempts left: {max_attempts - attempts}")
    return False

def atm_menu():
    print("\nATM Menu:")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Pay utility")
    print("5. Transaction history")
    print("6. Exit")

def select_utility():
    utilities = {
        "1": ("Electricity", 0),
        "2": ("Water", 0),
        "3": ("Internet", 0),
        "4": ("TV Subscription", 0),
        "5": ("Custom", 0)
    }
    print("\nUtilities:")
    for k, (name, _) in utilities.items():
        print(f"{k}. {name}")
    choice = input("Choose utility (number): ").strip()
    return utilities.get(choice, ("Custom", 0))

def safe_input_amount(prompt):
    s = input(prompt).strip()
    try:
        amt = float(s)
    except ValueError:
        raise ValueError("Please enter a valid numeric amount.")
    return amt

def main():
    # demo account (in a real program you'd load this securely)
    account = Account(owner="Demo User", pin="1234", balance=1000.0)
    print("Welcome to the ATM simulator.")
    if not authenticate(account):
        print("Authentication failed. Exiting.")
        return

    while True:
        atm_menu()
        choice = input("Select option: ").strip()
        try:
            if choice == "1":
                print(f"Current balance: ₦{account.get_balance():.2f}")
            elif choice == "2":
                amt = safe_input_amount("Enter deposit amount: ")
                account.deposit(amt)
                print(f"Deposited ₦{amt:.2f}. New balance: ₦{account.get_balance():.2f}")
            elif choice == "3":
                amt = safe_input_amount("Enter withdrawal amount: ")
                account.withdraw(amt)
                print(f"Withdrew ₦{amt:.2f}. New balance: ₦{account.get_balance():.2f}")
            elif choice == "4":
                util_name, _ = select_utility()
                amt = safe_input_amount(f"Enter amount to pay for {util_name}: ")
                account.pay_utility(util_name, amt)
                print(f"Paid ₦{amt:.2f} for {util_name}. New balance: ₦{account.get_balance():.2f}")
            elif choice == "5":
                n = input("How many recent transactions to show? (Enter for all): ").strip()
                last_n = int(n) if n.isdigit() and int(n) > 0 else None
                for rec in account.get_statement(last_n):
                    ts, ttype, amount, bal, note = rec
                    note_str = f" ({note})" if note else ""
                    print(f"{ts} - {ttype}{note_str}: ₦{amount:.2f} — Balance after: ₦{bal:.2f}")
            elif choice == "6":
                print("Thank you for using the ATM simulator. Goodbye.")
                break
            else:
                print("Invalid selection. Choose a number from the menu.")
        except ValueError as e:
            print("Error:", e)

if __name__ == "__main__":
    main()