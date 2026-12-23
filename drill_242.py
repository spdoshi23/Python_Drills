class BankAccount:
    bank_name = "SBI"
    total_accounts = 0

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1

    def display(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Bank: {self.bank_name}")

a1 = BankAccount("Rahul", 10000)
a2 = BankAccount("Priya", 25000)
a3 = BankAccount("Aman", 15000)

a1.bank_name = "HDFC"

BankAccount.bank_name = "ICICI"

a1.display()
a2.display()
a3.display()

print(BankAccount.total_accounts)