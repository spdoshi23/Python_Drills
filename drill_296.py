class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_details(self):
        print(self.name)
        print(self.age)


class Student(Person):
    def __init__(self, name, age, roll_no, course):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.course = course
    def show_details(self):
        super().show_details()
        print(self.roll_no)
        print(self.course)


class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject
    def show_details(self):
        super().show_details()
        print(self.employee_id)
        print(self.subject)


student1 = Student("Rahul", 19, 101, "CSE")
student2 = Student("Priya", 20, 102, "ECE")

teacher1 = Teacher("Amit", 35, "T01", "Mathematics")
teacher2 = Teacher("Neha", 32, "T02", "Python")

student1.show_details()
print()

student2.show_details()
print()

teacher1.show_details()
print()

teacher2.show_details()




