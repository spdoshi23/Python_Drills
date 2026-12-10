class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def display(self):
        print(f"Name: {self.name}")
        print(f"Balance: {self.balance}")

acc1 = BankAccount("Deep", 100)
acc2 = BankAccount("Deepa", 1000)

acc1.display()
acc2.display()

