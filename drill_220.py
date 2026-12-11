import time

def time_it(fx):
    def wrapper(*args, **kwargs):
        start = time.time()
        print(start)  

        result = fx(*args, **kwargs)

        end = time.time()
        print(end)        

        print(end - start)

        return result
    return wrapper

@time_it
def calculate():
    total = 0
    for i in range(1000000):
        total += i
    return total

print(calculate())

