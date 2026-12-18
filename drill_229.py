class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")

class Teacher(Employee):
    def __init__(self, name, employee_id, subject):
        super().__init__(name, employee_id)
        self.subject = subject
    def teach(self):
        self.show_details()
        print(f"Subject: {self.subject}")

class Developer(Employee):
    def __init__(self, name, employee_id, programming_language):
        super().__init__(name, employee_id)
        self.programming_language = programming_language
    def code(self):
        self.show_details()
        print(f"Programming Language: {self.programming_language}")

t = Teacher("Rahul", 104, "Mathematics")
t.teach()

d = Developer("Arjun", 102, "Python")
d.code()


