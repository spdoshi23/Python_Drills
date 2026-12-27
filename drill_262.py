class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
    def __eq__(self, other):
        return True if self.roll_no == other.roll_no else False
        
s1 = Student("Rahul", 101)
s2 = Student("Aman", 101)
s3 = Student("Rohit", 102)

print(s1 == s2)
print(s1 == s3)




