class Rectangle:
    def area(self):
        print(f"Area: {self.length * self.breadth}")

    def perimeter(self):
        print(f"Perimeter: {2 * (self.length + self.breadth)}")

r1 = Rectangle()
r2 = Rectangle()

r1.length = 5
r1.breadth = 7

r2.length = 10
r2.breadth = 14

r1.area()
r1.perimeter()

r2.area()
r2.perimeter()



