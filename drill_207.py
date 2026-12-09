class Employee:
    company = "Google"
    employee_count = 0

    def display(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {self.company}")

    def increase_salary(self, amount):
        self.salary += amount

    def change_company(self, new_company):
        self.company = new_company

e1 = Employee()
e2 = Employee()

e1.name = "Harry"
e1.salary = 100000

e2.name = "Tom"
e2.salary = 200000

e1.display()
e2.display()

e1.increase_salary(10000)

e2.change_company("Microsoft")

e1.display()
e2.display()

print(Employee.company)


