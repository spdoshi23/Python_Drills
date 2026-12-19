class BankAccount:
    def __init__(self, name, __initial_balance):
        self.name = name
        self.__balance = __initial_balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
    def withdraw(self, amount):
        if amount> 0 and self.__balance >= amount:
            self.__balance -= amount
        else:
            print("INSUFFICIENT BALANCE")
    def check_balance(self):
        print(self.__balance)

account = BankAccount("Jay", 5000)

account.deposit(2000)
account.withdraw(1500)
account.withdraw(10000)
account.check_balance()











