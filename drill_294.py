class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def show_details(self):
        print(self.name)
        print(self.salary)

class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language
    def show_details(self):
        super().show_details()
        print(self.language)

class Manager(Employee):
    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department = department
    def show_details(self):
        super().show_details()
        print(self.department)


dev = Developer("Rahul", 60000, "Python")
mgr = Manager("Amit", 80000, "Engineering")

dev.show_details()
print()
mgr.show_details()


