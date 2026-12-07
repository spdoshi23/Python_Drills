students = [
    ("Aman", 85),
    ("Riya", 32),
    ("Karan", 67),
    ("Neha", 28),
    ("Rahul", 91),
    ("Priya", 45)
]

passed = list(filter(lambda t: t[1] >= 40, students))
print(passed)


