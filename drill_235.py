class NumberUtils:
    @staticmethod
    def is_even(n):
        if n % 2 == 0:
            return True
        else:
            return False

    @staticmethod
    def square(n):
        return n ** 2

a = NumberUtils()

print(NumberUtils.is_even(8))
print(a.is_even(7))
print(NumberUtils.square(5))
print(a.square(9))




