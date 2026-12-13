def positive_result(fx):
    def wrapper(*args, **kwargs):
        result = fx(*args, **kwargs)
        if result > 0:
            print("Positive result")
        else:
            print("Zero or negative result")
        return result
    return wrapper

@positive_result
def calculate(a, b):
    return a - b

print(calculate(10, 5))
print(calculate(5, 10))
print(calculate(5, 5))