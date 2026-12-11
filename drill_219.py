def execution_logger(fx):
    def wrapper(*args, **kwargs):
        print("Function execution started")
        result = fx(*args, **kwargs)
        print("Function execution completed")
        return result
    return wrapper

@execution_logger
def calculate(a, b):
    return a * b

print(calculate(5, 4))
        
