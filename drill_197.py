employees = [
    ("Aman", 25000),
    ("Priya", 45000),
    ("Rahul", 32000),
    ("Neha", 60000),
    ("Karan", 18000),
    ("Riya", 52000)
]

from functools import reduce 

atleast_30k = list(filter(lambda t: t[1] >= 30000, employees))
only_pay_atleast_30k = list(map(lambda u: u[1], atleast_30k))
total_pay_atleast_30k = reduce(lambda v, w: v + w, only_pay_atleast_30k)

average = total_pay_atleast_30k / len(only_pay_atleast_30k)
print(average)


