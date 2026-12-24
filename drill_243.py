class Student:
    school = "ABC School"

    def show(self):
        print(f"Name: {self.name}")
        print(f"School: {self.school}")

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school

s1 = Student()
s2 = Student()

s1.name = "Harry"
s2.name = "Tapan"

s1.change_school("XYZ School")

s1.show()
s2.show()

print(Student.school)








