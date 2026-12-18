class Person:
    def __init__(self, name):
        self.name = name
    def show_name(self):
        print(f"Name: {self.name}")

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id
    def show_student(self):
        print(f"Student ID: {self.student_id}")

class Employee(Person):
    def __init__(self, name, employee_id):
        super().__init__(name)
        self.employee_id = employee_id
    def show_employee(self):
        print(f"Employee ID: {self.employee_id}")

class TeachingAssistant(Student, Employee):
    def __init__(self, name, student_id, employee_id):
        Person.__init__(self, name)
        self.student_id = student_id
        self.employee_id = employee_id
    def show_role(self):
        print("I am both a student and an employee.")

ta = TeachingAssistant("Rahul", 101, 501)

ta.show_name()
ta.show_student()
ta.show_employee()
ta.show_role()