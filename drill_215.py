class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, amount):
        self.price = self.price - amount

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Price: {self.price}")

m1 = Mobile("Samsung", "Galaxy S24", 75000)
m1.apply_discount(2000)
m1.display()


