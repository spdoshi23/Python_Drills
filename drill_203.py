class Laptop:
    brand = "Asus"
    category = "Vivobook"

l1 = Laptop()
l2 = Laptop()

print(l1.brand)
print(l2.brand)

Laptop.brand = "HP"

print(l1.brand)
print(l2.brand)

l1.brand = "Dell"

Laptop.brand = "Lenovo"

print(l1.brand)
print(l2.brand)
print(Laptop.brand)


