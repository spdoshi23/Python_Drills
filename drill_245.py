class Employee:
    company = "Google"
    total_employees = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.total_employees += 1

    def show(self):
        print(f"Name: {self.name}")
        print(f"Company: {self.company}")

    @classmethod
    def change_company(cls, changed_company):
        cls.company = changed_company

    @classmethod
    def show_total(cls):
        print(cls.total_employees)


e1 = Employee("Harry", 50000)
e2 = Employee("Tapan", 60000)
e3 = Employee("Shiv", 55000)

e2.change_company("Nvidia")

e1.show()
e2.show()
e3.show()

Employee.show_total()








