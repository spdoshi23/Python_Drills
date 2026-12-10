class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def annual_salary(self):
        print(f"Annual Salary: {self.salary * 12}")

e1 = Employee("Rahul", 50000, "Engineering")
e2 = Employee("Priya", 65000, "Marketing")

e1.annual_salary()
e2.annual_salary()

