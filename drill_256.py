class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
    def start(self):
        super().start()
        print("Car engine started successfully")
    def show_info(self):
        print(self.brand)
        print(self.model)


car1 = Car("Toyota", "Fortuner")
car1.start()
car1.show_info()




