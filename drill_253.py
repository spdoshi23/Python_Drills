class BankAccount:
    bank = "SBI"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount


a1 = BankAccount("Rahul", 5000)

print("deposit" in dir(a1))
print(a1.__dict__)
help(BankAccount)