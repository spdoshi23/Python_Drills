import os

path = os.getcwd()
print(path)

for f in os.listdir(path):
    print(f)

print(os.path.exists(path))



