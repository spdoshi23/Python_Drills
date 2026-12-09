class Employee:
    company = "Google"
    location = "Bangalore"

e1 = Employee()
e2 = Employee()
e3 = Employee()

e1.name = "Shubham"
e1.salary = 10000000

e2.name = "Param"
e2.salary = 4000000

e3.name = "Pratham"
e3.salary = 5000000

print(e1.name, e1.salary, e1.company)
print(e2.name, e2.salary, e2.company)
print(e3.name, e3.salary, e3.company)

e2.company = "Microsoft"

print(e1.company)
print(e2.company)
print(e3.company)

print(Employee.company)


