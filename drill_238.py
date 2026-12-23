class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    @staticmethod
    def is_valid_amount(amount):
        if amount > 0:
            return True
        else:
            return False

    def deposit(self, amount):
        if self.is_valid_amount(amount):
            self.balance = self.balance + amount
        else:
            print("Enter valid amount")

    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            print("Enter valid amount")
        elif self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient balance")
            
    def display_balance(self):
        print(f"Current balance: {self.balance}")

    @staticmethod
    def calculate_interest(balance, rate):
        return balance * (rate / 100)

    
acc1 = BankAccount("Rahul", 10000)
acc2 = BankAccount("Aman", 25000)

acc1.deposit(2000)
acc2.withdraw(5000)
acc1.withdraw(-500)
print(acc1.calculate_interest(acc1.balance, 5))
acc1.withdraw(20000)   
acc1.withdraw(-500)    
acc1.deposit(-500)     
acc1.withdraw(3000)    
print(BankAccount.calculate_interest(acc1.balance, 5))





