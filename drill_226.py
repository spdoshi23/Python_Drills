class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"{self.name} is {self.age} years old")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course
    def Displaycourse(self):
        print(f"Course: {self.course}")

s = Student("Jay", 19, "CSE")
s.introduce()
s.Displaycourse()

