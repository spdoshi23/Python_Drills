class Product:
    def __init__(self, name,price, quantity):
        self.name = name
        self.price = price 
        self.quantity = quantity

    @classmethod
    def from_string(cls, string):
        name, price, quantity = string.split("-")
        return cls(name, int(price), int(quantity))
        
string1 = "Laptop-55000-2"
o1 = Product.from_string(string1)
print(o1.name)
print(o1.price)
print(o1.quantity)




