class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary
    def __str__(self):
        return f"{self.name} is {self.age} years old and earns {self.salary}"       
    def __repr__(self):
        return f"Employee('{self.name}', {self.age}, {self.salary})"

e1 = Employee("Rahul", 20, 50000)

print(e1)
print(repr(e1))



