class Student:
    def __init__(self, name, age, course, cgpa):
        self.name = name
        self.age = age
        self.course = course
        self.cgpa = cgpa

    @classmethod
    def from_dict(cls, dictionary):
        name = dictionary["name"]
        age = dictionary["age"]
        course = dictionary["course"]
        cgpa = dictionary["cgpa"]

        return cls(name, float(age), course, float(cgpa))


student_data = {
    "name": "Rahul",
    "age": 19,
    "course": "CSE",
    "cgpa": 9.2
}
s1 = Student.from_dict(student_data)
print(s1.name)
print(s1.age)
print(s1.course)
print(s1.cgpa)






