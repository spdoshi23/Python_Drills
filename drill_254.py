class Employee:
    company = "Google"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


e1 = Employee("Rahul", 50000)

e1.department = "Engineering"

print(e1.__dict__)
print("company" in dir(e1))
print("display" in e1.__dict__)
print("department" in e1.__dict__)
