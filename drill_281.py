class Sensor:
    def __init__(self, sensor_id):
        self.sensor_id = sensor_id
        self.readings = []
    def add_reading(self, value):
        self.readings.append(value)
        return self.readings
    def get_average(self):
        avg = sum(self.readings) / len(self.readings)
        return avg
    
class TemperatureSensor(Sensor):
    def __init__(self, sensor_id, calibration_offset):
        super().__init__(sensor_id)
        self.calibration_offset = calibration_offset
    def add_reading(self, value):
        corrected_value = value + self.calibration_offset        
        super().add_reading(corrected_value)
    def get_max_temperature(self):
        max_reading = self.readings[0]
        for reading in self.readings:
            if reading > max_reading:
                max_reading = reading
        return max_reading

sensor = TemperatureSensor("TEMP001", 2.5)

sensor.add_reading(25)
sensor.add_reading(30)
sensor.add_reading(28)

print("Sensor ID:", sensor.sensor_id)
print("Calibrated readings:", sensor.readings)
print("Average temperature:", sensor.get_average())
print("Maximum temperature:", sensor.get_max_temperature())



