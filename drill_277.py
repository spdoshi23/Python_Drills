class ShoppingCart:
    def __init__(self, items):
        self.items = items
    def __add__(self, other):
        return ShoppingCart(self.items | other.items)
    def __len__(self):
        return len(self.items)
    def __gt__(self, other):
        return sum(self.items.values()) > sum(other.items.values())
    def __str__(self):
        sum(self.items.values())
        result = "Shopping Cart:\n"
        for item, price in self.items.items():
            result  += f"{item}: ₹{price}\n"       
        return result
    

cart1 = ShoppingCart({
    "Laptop": 50000,
    "Mouse": 1000
})

cart2 = ShoppingCart({
    "Keyboard": 2000,
    "Monitor": 12000
})

cart3 = cart1 + cart2

print(len(cart3))       # 4
print(cart1 > cart2)    # True
print(cart3)








