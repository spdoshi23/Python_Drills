class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language


class SeniorDeveloper(Developer):
    def __init__(self, name, salary, language, experience):
        self.experience = experience
        super().__init__(name, salary, language)
    def show_details(self):
        super().show_details()
        print(f"Programming Language: {self.language}")
        print(f"Experience: {self.experience} years")


dev = SeniorDeveloper("Rahul", 80000, "Python", 5)
dev.show_details()



