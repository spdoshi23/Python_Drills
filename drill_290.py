class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def show_brand(self):
        print(self.brand)

class Car(Vehicle):
    def __init__(self, brand, model):
        Vehicle.__init__(self, brand)
        self.model = model
    def show_model(self):
        print(self.model)

class ElectricCar(Car):
    def __init__(self, brand, model, battery_capacity):
        Car.__init__(self, brand, model)
        self.battery_capacity = battery_capacity
    def show_battery(self):
        print(self.battery_capacity)


car = ElectricCar("Tesla", "Model 3", "75 kWh")

car.show_brand()
car.show_model()
car.show_battery()





