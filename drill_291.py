class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_balance(self):
        print(f"Balance: {self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, holder, balance, interest_rate):
        BankAccount.__init__(self, holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self.balance = self.balance + (self.balance * self.interest_rate) 


class PremiumSavingsAccount(SavingsAccount):
    def __init__(self, holder, balance, interest_rate, cashback):
        SavingsAccount.__init__(self, holder, balance, interest_rate)
        self.cashback = cashback

    def show_cashback(self):
        print(f"Cashback: {self.cashback}")


account = PremiumSavingsAccount("Rahul", 10000, 0.05, 500)

account.deposit(2000)
account.add_interest()
account.show_balance()
account.show_cashback()





