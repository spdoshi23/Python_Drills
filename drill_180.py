with open("stu.txt", "r") as m:
    details = m.readlines()

    student = []
    mark = []
    for info in details:
        parts = info.strip().split(",")
        student.append(parts[0])
        mark.append(parts[1:])

    for name, marks in zip(student, mark):
        numbers = [int(x) for x in marks]
        print(f"Student: {name}")
        print(f"Total: {sum(numbers)}")
        print(f"Average: {sum(numbers) / len(numbers)}")
        if all(x >= 40 for x in numbers):
            print(f"Result: Pass")
        else:
            print(f"Result: Fail")
    
