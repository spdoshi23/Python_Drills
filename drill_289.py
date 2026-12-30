class Person:
    def __init__(self, name):
        self.name = name
    def show_name(self):
        print(self.name)

class Employee(Person):
    def __init__(self, name, employee_id):
        Person.__init__(self, name)
        self.employee_id = employee_id
    def show_id(self):
        print(self.employee_id)

class Manager(Employee):
    def __init__(self, name, employee_id, department):
        Employee.__init__(self,name, employee_id)
        self.department = department
    def show_department(self):
        print(self.department)


manager = Manager("Rahul", 101, "Engineering")

manager.show_name()
manager.show_id()
manager.show_department()


