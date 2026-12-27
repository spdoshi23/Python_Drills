class Person:
    def introduce(self): 
        print("I am a person")

class Student(Person):
    def introduce(self):
        super().introduce()
        print("I am a student")

class CollegeStudent(Student):
    def introduce(self):
        super().introduce()
        print("I am a college student")

cs = CollegeStudent()
cs.introduce()
