class ShoppingCart:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
    def __call__(self, *args, **kwds):
        print(f"Shopping cart opened!")

cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

print(len(cart))
cart()





