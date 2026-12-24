class Bank:
    bank_name = "SBI"

    def show_details(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Bank: {self.bank_name}")

    @classmethod
    def change_bank(cls, change_bank):
        cls.bank_name = change_bank

a1 = Bank()
a2 = Bank()

a1.account_holder = "Tapan"
a2.account_holder = "Shiv"

a1.change_bank("HDFC")
a1.bank_name = "ICICI"

a1.show_details()
a2.show_details()










