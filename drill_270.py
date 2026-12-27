class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def area(self):
        return self.x * self.y

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * (self.radius ** 2)

rect = Rectangle(10, 5)
cir = Circle(7)

print(rect.area())
print(cir.area())