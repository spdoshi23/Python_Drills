def star_decorator(fx):
    def wrapper():
        print("**********")
        fx()
        print("**********")
    return wrapper

@star_decorator
def welcome():
    print("Welcome to Python Programming!")

welcome()


