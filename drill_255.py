class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def show_details(self):
        print(self.name)
        print(self.salary)

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    def show_details(self):
        print(self.name)
        print(self.salary)        
        print(self.programming_language)


dev1 = Developer("Rahul", 60000, "Python")
dev1.show_details()





