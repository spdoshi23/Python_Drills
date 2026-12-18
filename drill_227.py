class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def show_brand(self):
        print(f"Brand: {self.brand}")

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
    def show_model(self):
        self.show_brand()
        print(f"Model: {self.model}")

class ElectricCar(Car):
    def __init__(self, brand, model, battery_capacity):
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity
    def show_battery(self):
        self.show_brand()
        self.show_model()
        print(f"Battery Capacity: {self.battery_capacity}")
        
e = ElectricCar("Tesla", "Model 3", "75 kWh")
e.show_battery()


