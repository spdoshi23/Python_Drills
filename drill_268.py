class ShoppingCart:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
    def __str__(self):
        return f"Shopping cart with {len(self.items)} items"
    def __getitem__(self, key):
        return self.items[key]
    def __iter__(self):
        return iter(self.items)
    def __contains__(self, item):
        if item in self.items:
            return True
        else:
            return False
    def __call__(self, *args, **kwds):
        print("Opening shopping cart...")

cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

print(cart)
print(len(cart))
print(cart[0])
print(cart[1:])

print("Mouse" in cart)
print("Monitor" in cart)

for item in cart:
    print(item)

cart()




