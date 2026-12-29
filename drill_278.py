class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def __add__(self, amount):
        return BankAccount(self.name, self.balance + amount)
    def __sub__(self, amount):
        if self.balance > amount:
            return BankAccount(self.name, self.balance - amount)
        else:
            print("Insufficient Balance")
    def __gt__(self, other):
        return self.balance > other.balance
    def __eq__(self, other):
        return self.balance == other.balance
    def __str__(self):
        return f"Name: {self.name}\nBalance: {self.balance}"
    

a1 = BankAccount("Alex", 10000)
a2 = BankAccount("Bob", 7000)

a3 = a1 + 2000
a4 = a1 - 3000

print(a3)       # Alex, ₹12000
print(a4)       # Alex, ₹7000

print(a1 > a2)  # True
print(a1 == a2) # False

print(a1)       # Alex, ₹10000 (unchanged)







