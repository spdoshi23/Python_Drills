with open("mark.txt", "r") as m:
    details = m.readlines()
    for i, mark in enumerate(details, start= 1):
        marks = mark.strip().split(",")
        numbers = [int(x) for x in marks]
        print(f"Student {i}:")
        print(f"Total = {sum(numbers)}")
        print(f"Average = {sum(numbers) / len(numbers)}")
    
