class Father:
    def __init__(self, name):
        self.name = name

    def show(self):
        print(f"Father: {self.name}")


class Mother:
    def __init__(self, hobby):
        self.hobby = hobby

    def show_hobby(self):
        print(f"Hobby: {self.hobby}")


class Child(Father, Mother):
    def __init__(self, name, hobby):
        Father.__init__(self, name)
        Mother.__init__(self, hobby)

c = Child("Rahul", "Cricket")
c.show()
c.show_hobby()










