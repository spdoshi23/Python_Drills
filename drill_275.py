class Money:
    def __init__(self, amount):
        self.amount = amount
    def __str__(self):
        return f"Amount: ₹{self.amount}"
    def __mul__(self, number):
        return Money(self.amount * number)
    def __truediv__(self, number):
        return Money(self.amount / number)

m1 = Money(1000)

print(m1 * 3)     # ₹3000
print(m1 / 4)     # ₹250
print(type(m1*3)) # Money object




