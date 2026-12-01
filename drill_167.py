import os

path = os.getcwd()
print(path)

for f in os.listdir(path):
    item_path = os.path.join(path, f)
    if os.path.isfile(item_path):
        print(f"FILE: {f}")
    elif os.path.isdir(item_path):
        print(f"FOLDER: {f}")







