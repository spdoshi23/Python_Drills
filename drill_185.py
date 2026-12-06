largest = lambda a, b, c: a if a>=b and a>=c else b if b>=a and b>=c else c
print(largest(10, 25, 15))  # 25
print(largest(50, 20, 30))  # 50
print(largest(7, 7, 3))     # 7