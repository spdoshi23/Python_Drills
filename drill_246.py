class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")

    @classmethod
    def from_string(cls, string):
        name, price = string.split("-")
        return cls(name, int(price))


p1 = Product.from_string("iPhone-80000")
p1.show()





