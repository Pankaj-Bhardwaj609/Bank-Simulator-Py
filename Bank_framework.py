class Bank:
    Bname = "State Bank of India"
    branch = "Pauri Garhwal"
    ifsc = "SBIN0001234"
    phone = 1234567890

    @classmethod
    def show_welcome(cls, service_name="Bank"):
        print(f"\nWelcome to {cls.Bname} {service_name}")
        print(f"Branch: {cls.branch}")
        print(f"IFSC: {cls.ifsc}")
        print(f"Phone: {cls.phone}")

    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = float(balance)

    def update_balance(self, amount, transaction_type):
        if transaction_type == "deposit":
            return self.deposit(amount)

        if transaction_type == "withdraw":
            return self.withdraw(amount)

        print("Invalid transaction type.")
        return False
    
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return False

        self.balance += amount
        print(f"Amount {amount} deposited successfully. Current balance: {self.balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
            return False

        if amount > self.balance:
            print("Insufficient balance.")
            return False

        self.balance -= amount
        print(f"Amount {amount} withdrawn successfully. Current balance: {self.balance}")
        return True

    def show_balance(self):
        print(f"Customer: {self.name}")
        print(f"Account Number: {self.acc_no}")
        print(f"Current Balance: {self.balance}")
