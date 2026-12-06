employees = [
    ("Rahul", 45000, 25),
    ("Priya", 60000, 28),
    ("Aman", 45000, 22),
    ("Neha", 70000, 30),
    ("Karan", 60000, 24)
]

sorted_employees = sorted(employees, key=lambda x: (x[1],-x[2]), reverse=True)
print(sorted_employees)
