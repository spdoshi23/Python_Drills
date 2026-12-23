class Student:
    school_name = "DPS"
    total_students = 0

    def __init__(self, name, branch):
        self.name = name
        self.branch = branch
        Student.total_students += 1

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Branch: {self.branch}")
        print(f"School: {self.school_name}")


s1 = Student("Aksh", "Science")
s2 = Student("Chris", "Arts")
s3 = Student("Daksh", "Commerce")

s1.show_details()
s2.show_details()
s3.show_details()

print(Student.total_students)




