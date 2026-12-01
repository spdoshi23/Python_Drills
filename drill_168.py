import os

path = os.getcwd()
print(path)

os.makedirs(os.path.join("OS_Practice", "Python"), exist_ok=True)

file_path = os.path.join("OS_Practice", "notes.txt")
if os.path.exists(file_path):
    print("Notes file found")
else:
    print("Notes file not found")

os.rmdir(os.path.join("OS_Practice", "Python"))
os.rmdir("OS_Practice")














