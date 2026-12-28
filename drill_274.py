class Distance:
    def __init__(self, meters):
        self.meters = meters
    def __str__(self):
        return f"Distance: {self.meters} meters"
    def __add__(self, other):
        return Distance(self.meters + other.meters)
    def __sub__(self, other):
        return Distance(self.meters - other.meters)
        
    
d1 = Distance(500)
d2 = Distance(300)

print(d1)       # 500 meters
print(d2)       # 300 meters

d3 = d1 + d2
print(d3)       # 800 meters

d4 = d1 - d2
print(d4)       # 200 meters

print(type(d3)) # <class '__main__.Distance'>


