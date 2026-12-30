class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")
        super().show()

class C(B):
    def show(self):
        print("C")
        super().show()

class D(C):
    def show(self):
        print("D")
        super().show()

obj = D()
obj.show()










