class ShoppingCart:
    store_name = "Amazon"

    def add_item(self, item, price):
        self.cart[item] = price

    def remove_item(self, item):
        self.cart.pop(item, None)

    def display_cart(self):
        for item, price in self.cart.items():
            print(f"{item}: {price}")

c1 = ShoppingCart()
c2 = ShoppingCart()

c1.cart = {}
c2.cart = {}

c1.add_item("apple", 10)
c1.add_item("banana", 20)
c1.add_item("kiwi", 30)

c2.add_item("ball", 50)
c2.add_item("bat", 100)

c1.display_cart()
c2.display_cart()

c1.remove_item("kiwi")

c1.display_cart()
c2.display_cart()














