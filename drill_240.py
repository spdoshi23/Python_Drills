class Employee:
    company = "Google"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {self.company}")


e1 = Employee("Rahul", 50000)
e2 = Employee("Priya", 65000)
e3 = Employee("Aman", 45000)

Employee.company = "Microsoft"

e1.display()
e2.display()
e3.display()

print("Total Employees:", Employee.employee_count)





















