class Employee:
    def __init__(self, name, employee_id, salary, department):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.department = department

    @classmethod
    def from_list(cls, data):
        name, employee_id, salary, department = data
        return cls(name, int(employee_id), float(salary), department)

employee_data = ["Rohan", 101, 45000, "Engineering"]
o1 = Employee.from_list(employee_data)

print(o1.name)
print(o1.employee_id)
print(o1.salary)
print(o1.department)




