name = input("Enter name: ")
marks = int(input("Enter marks: "))

with open("marks.txt", 'w') as f:
    f.write(f"Student Details:\n{name}\n{marks}" )

with open("marks.txt", 'r') as g:
    text = g.read()
    print(text)


