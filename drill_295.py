class Shape:
    def __init__(self, colour):
        self.colour = colour
    def show_details(self):
        print(self.colour)

class Circle(Shape):
    def __init__(self, colour, radius):
        super().__init__(colour)
        self.radius = radius
    def show_details(self):
        super().show_details()
        print(self.radius)

class Rectangle(Shape):
    def __init__(self, colour, length, width):
        super().__init__(colour)
        self.length = length
        self.width = width
    def show_details(self):
        super().show_details()
        print(self.length)
        print(self.width)
        
class Triangle(Shape):
    def __init__(self, colour, base, height):
        super().__init__(colour)
        self.base = base
        self.height = height
    def show_details(self):
        super().show_details()
        print(self.base)
        print(self.height)


circle = Circle("Red", 5)

rectangle = Rectangle("Blue", 10, 6)

triangle = Triangle("Green", 8, 4)

circle.show_details()
print()

rectangle.show_details()
print()

triangle.show_details()






