class Account:
    def __init__(self):
        self.__balance = 10000

a = Account()

# print(a.__balance)                        AttributeError: 'Account' object has no attribute '__balance'
print(a._Account__balance)                # 10000

