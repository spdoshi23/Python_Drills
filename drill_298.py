class Person:
    def __init__(self, name, age, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age

    def show_details(self):
        print(self.name)
        print(self.age)


class Employee(Person):
    def __init__(self, name, age, employee_id, salary, **kwargs):
        super().__init__(name=name, age=age, **kwargs)
        self.employee_id = employee_id
        self.salary = salary

    def show_details(self):
        super().show_details()
        print(self.employee_id)
        print(self.salary)


class Skills:
    def __init__(self, programming_language, experience, **kwargs):
        super().__init__(**kwargs)
        self.programming_language = programming_language
        self.experience = experience

    def show_skills(self):
        print(self.programming_language)
        print(self.experience)


class SeniorDeveloper(Employee, Skills):
    def __init__(self, name, age, employee_id, salary, programming_language, experience, team_size):
        super().__init__(
            name=name,
            age=age,
            employee_id=employee_id,
            salary=salary,
            programming_language=programming_language,
            experience=experience,
        )
        self.team_size = team_size

    def show_details(self):
        super().show_details()
        self.show_skills()
        print(self.team_size)


dev = SeniorDeveloper("Rahul", 25, "E101", 90000, "Python", "4 years", 6)

dev.show_details()