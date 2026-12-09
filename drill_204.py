class BankAccount:
    bank_name = "SBI"

    def display(self):
        print(f"Account holder: {self.name}")
        print(f"Balance: {self.balance}")
        print(f"Bank: {self.bank_name}")

acc1 = BankAccount()
acc2 = BankAccount()

acc1.name = "Raj"
acc1.balance = 100000

acc2.name = "Rajesh"
acc2.balance = 20000

acc1.display()
acc2.display()


