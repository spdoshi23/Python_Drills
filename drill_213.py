class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print(f"Area: {self.length * self.breadth}")

r1 = Rectangle(10, 15)
r2 = Rectangle(10, 20)

r1.area()
r2.area()


