numbers = [12, 5, 8, 21, 30, 7, 16, 3, 40]

even = list(filter(lambda k: k % 2 == 0, numbers))
sq_even = list(map(lambda j: j ** 2, even))

print(sq_even)

