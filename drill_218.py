def uppercase_decorator(fx):
    def wrapper(*args, **kwargs):
        result = fx(*args, **kwargs)
        result = result.upper()
        return result
    return wrapper

@uppercase_decorator
def greet(name):
    return f"Hello {name}, welcome to Python!"

print(greet("Shubham"))
