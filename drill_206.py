class MobilePhone:
    operating_system = "Android"

    def show_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Operating System: {self.operating_system}")

    def change_model(self, new_model):
        self.model = new_model

m1 = MobilePhone()
m2 = MobilePhone()

m1.brand = "Oppo"
m1.model = "12"

m2.brand = "Samsung"
m2.model = "S-24"

m1.show_details()
m2.show_details()

m1.change_model("13")

m1.show_details()
m2.show_details()


