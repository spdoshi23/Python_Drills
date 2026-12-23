class Employee:
    company = "Google"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name, self.company)


e1 = Employee("Rahul")
e2 = Employee("riPya")

e1.company = "Microsoft"
Employee.company = "Amazon"

e1.display()
e2.display()

print(Employee.company)


#e1 HAS MICROSOFT STORED IN INSTANCE VARIABLE NOW, SO EVEN AFTER CHANGING CLASS VARIABLE, e1's COMPANY REMAINS MICROSOFT

