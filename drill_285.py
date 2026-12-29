class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C:
    def show(self):
        print("C")

class D(A, B, C):
    pass

D().show()
print(D.mro())