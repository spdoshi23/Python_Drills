class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def __bool__(self):
        if self.balance > 0:
            return True
        else: 
            return False
        
a1 = BankAccount(5000)
a2 = BankAccount(0)
a3 = BankAccount(-100)

print(bool(a1))
print(bool(a2))
print(bool(a3))







