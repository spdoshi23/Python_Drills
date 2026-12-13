bdict = {}

while True:
    print("Options:\n")
    print("1. Add a birthday using split and join method\n")
    print("2. Trace a birthday with a dictionary data structure\n")
    print("3. Exit\n")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        str = input("Enter your name and birthday in this format: name dd mm yyyy")
        l1 = str.split()
        name = l1[0]
        birthdate = "/".join(l1[1:])
        bdict[name] = birthdate
        print(f"Added {name}'s birthday.")

    elif choice == "2":
        name = input("Enter the name to find: ").strip()
        if name in bdict.keys():
            birthday = bdict[name]
            print(f"{name}'s birthday is on {birthday}.")
        else:
            print(f"No birthday found for {name}.")

    elif choice == "3":
        print("Exiting the program.")
        break

    else:
        print("Invalid choice.")


