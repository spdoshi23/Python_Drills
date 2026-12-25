class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    @classmethod
    def from_tuple(cls, tuple):
        account_holder = tuple[0]
        account_number = tuple[1]
        balance = tuple[2]
        return cls(account_holder, int(account_number), float(balance))

account_data = ("Aman", 123456789, 25000)
o1 = BankAccount.from_tuple(account_data)

print(o1.account_holder)
print(o1.account_number)
print(o1.balance)