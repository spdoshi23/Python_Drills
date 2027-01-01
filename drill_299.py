class Person:
    def __init__(self, name, age, **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age

    def show_details(self):
        print(self.name)
        print(self.age)


class Student(Person):
    def __init__(self, roll_no, course, **kwargs):
        super().__init__(**kwargs)
        self.roll_no = roll_no
        self.course = course

    def show_details(self):
        super().show_details()
        print(self.roll_no)
        print(self.course)


class Athlete(Person):
    def __init__(self, sport, hours, **kwargs):
        super().__init__(**kwargs)
        self.sport = sport
        self.hours = hours

    def show_details(self):
        super().show_details()
        print(self.sport)
        print(self.hours)


class SportsStudent(Student, Athlete):
    def __init__(self, name, age, roll_no, course, sport, hours, team_name):
        super().__init__(
            name=name,
            age=age,
            roll_no=roll_no,
            course=course,
            sport=sport,
            hours=hours,
        )
        self.team_name = team_name

    def show_details(self):
        super().show_details()
        print(self.team_name)


sports_student = SportsStudent(
    "Aarav",
    20,
    105,
    "CSE",
    "Basketball",
    3,
    "BMS Warriors",
)

sports_student.show_details()