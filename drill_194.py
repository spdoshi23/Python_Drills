numbers = [12, 5, 8, 20, 3, 7]

from functools import reduce

product = reduce(lambda a, b: a*b, numbers)
print(product)

