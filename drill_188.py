students = [
    ("Aman", 78),
    ("Riya", 92),
    ("Karan", 65),
    ("Neha", 88),
    ("Dev", 95)
]

sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
print(sorted_students)