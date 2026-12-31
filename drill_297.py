class Person:
    def __init__(self, name, age, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age

    def show_details(self):
        print(self.name)
        print(self.age)


class Student(Person):
    def __init__(self, roll_no, **kwargs):
        super().__init__(**kwargs)
        self.roll_no = roll_no

    def show_details(self):
        super().show_details()
        print(self.roll_no)


class Employee(Person):
    def __init__(self, employee_id, **kwargs):
        super().__init__(**kwargs)
        self.employee_id = employee_id

    def show_details(self):
        super().show_details()
        print(self.employee_id)


class TeachingAssistant(Student, Employee):
    def __init__(self, name, age, roll_no, employee_id, subject):
        super().__init__(
            name=name,
            age=age,
            roll_no=roll_no,
            employee_id=employee_id,
        )
        self.subject = subject

    def show_details(self):
        super().show_details()
        print(self.subject)


ta = TeachingAssistant("Aarav", 24, 101, "TA01", "Python")

ta.show_details()