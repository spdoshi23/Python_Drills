numbers = [12, 5, 8, 21, 30, 7, 16, 3, 40, 11]

from functools import reduce

above_ten = list(filter(lambda i: i > 10, numbers))
sq_above_ten = list(map(lambda j: j ** 2, above_ten))
sum_sq_above_ten = reduce(lambda k, l: k + l, sq_above_ten)

print(sum_sq_above_ten)


