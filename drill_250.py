class Employee:
    def __init__(self, name, employee_id, salary, department):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.department = department

    @classmethod
    def from_list(cls, list):
        name = list[0]
        employee_id = list[1]
        salary = list[2]
        department = list[3]
        return cls(name, employee_id, salary, department)

employee_data = ["Rohan", 101, 45000, "Engineering"]
o1 = Employee.from_list(employee_data)

print(o1.name)
print(o1.employee_id)
print(o1.salary)
print(o1.department)




