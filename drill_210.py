class BankAccount:
    bank_name = "SBI"

    def display_balance(self):
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount

    def transfer(self, other_account, amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            other_account.balance = other_account.balance + amount
        else:
            print("Insufficent Balance")

acc1 = BankAccount()
acc2 = BankAccount()

acc1.name = "Shubham"
acc1.balance = 10000

acc2.name = "Rahul"
acc2.balance = 5000

acc1.deposit(5000)

acc2.withdraw(2000)

acc1.transfer(acc2, 3000)

acc1.display_balance()
acc2.display_balance()


