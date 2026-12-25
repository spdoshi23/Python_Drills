class Student:
    college = "BMSCE"
    def __init__(self, name, usn, cgpa):
        self.name = name
        self.usn = usn  
        self.cgpa = cgpa

s1 = Student("Rahul", "1BM26CS001", 9.2)
s2 = Student("Aman", "1BM26CS002", 8.7)

print(s1.__dict__)
print(s2.__dict__)
print(dir(s1))

print("college" in s1.__dict__)
print("college" in dir(s1))


