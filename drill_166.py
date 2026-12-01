import os

path = os.getcwd()
print(path)

if os.path.exists("OS_Practice"):
    print("Folder already exists")
else:
    os.mkdir("OS_Practice")
    print("Folder created successfully")

os.rmdir("OS_Practice")
print("Folder deleted")

print(os.path.exists("OS_Practice"))








