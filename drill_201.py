class Student:
    college = "BMSCE"
    course = "CSE"
    year = 1

s1 = Student()
s2 = Student()

print(s1.college, s1.course)
print(s2.college, s2.course)

s1.course = "ISE"

print(s1.course)
print(s2.course)

