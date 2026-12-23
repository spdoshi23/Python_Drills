class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name)
        print(self.salary)

    @staticmethod
    def is_valid_salary(salary):
        if salary > 0:
            return True
        else:
            return False

    @staticmethod
    def calculate_bonus(salary):
        return salary * 0.1


emp1 = Employee("Rahul", 50000)
emp2 = Employee("Aman", -2000)

emp1.display()
emp2.display()

print(Employee.is_valid_salary(emp1.salary))
print(emp2.is_valid_salary(emp2.salary))

print(Employee.calculate_bonus(emp1.salary))
print(emp2.calculate_bonus(emp2.salary))










