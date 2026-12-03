note = input("Enter your note: ")
with open("notes.txt", 'a') as f:
    f.write(f"\n{note}")

choice = input("Do you want to add another note? (yes/no): ")

while choice == "yes":
    note = input("Enter your note: ")
    with open("notes.txt", 'a') as f:
        f.write(f"\n{note}")
    choice = input("Do you want to add another note? (yes/no): ")

    if choice == "no":
        break

with open("notes.txt", 'r') as g:
    text = g.read()
    print(text)



