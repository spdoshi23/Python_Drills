class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def show_details(self):
        print(self.name)
        print(self.salary)

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language


d = Developer("Alex", 60000, "Python")
d.show_details()
print(d.programming_language)


