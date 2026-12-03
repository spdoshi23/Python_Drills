with open("student.txt", "a") as f:
    f.write("\nYear: First Year")

with open("student.txt", "r") as f:
    text = f.read()
    print(text)