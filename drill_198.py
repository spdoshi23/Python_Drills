employees = [
    ("Aman", "IT", 45000),
    ("Priya", "HR", 35000),
    ("Rahul", "IT", 60000),
    ("Neha", "Finance", 55000),
    ("Karan", "IT", 28000),
    ("Riya", "Finance", 75000),
    ("Arjun", "HR", 42000),
    ("Sneha", "IT", 80000),
    ("Vikram", "Finance", 30000)
]

from functools import reduce

atleast_40k = list(filter(lambda a: (a[1] == "IT" and a[2] >= 40000), employees))
pay_atleast_40k = list(map(lambda b: b[2], atleast_40k))
plus_10pr_atleast_40k = list(map(lambda c: c + c * 0.1, pay_atleast_40k))
total_plus_10pr_atleast_40k = reduce(lambda d, e: d + e, plus_10pr_atleast_40k)

average = total_plus_10pr_atleast_40k / len(plus_10pr_atleast_40k)
print(average)


