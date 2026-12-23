class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return 9/5 * (c) + 32

    @staticmethod
    def fahrenheit_to_celsius(f):
        return 5/9 * (f - 32)

a = Temperature()

print(Temperature.celsius_to_fahrenheit(0))
print(a.celsius_to_fahrenheit(100))
print(Temperature.fahrenheit_to_celsius(32))
print(a.fahrenheit_to_celsius(212))


