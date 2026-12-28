class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def __gt__(self, other):
        return self.marks > other.marks
    def __lt__(self, other):
        return self.marks < other.marks
    def __eq__(self, other):
        return self.marks == other.marks


s1 = Student("Alex", 85)
s2 = Student("Bob", 92)
s3 = Student("Charlie", 85)

print(s1 > s2)   # False
print(s1 < s2)   # True
print(s1 == s3)  # True
print(s2 > s1)   # True





