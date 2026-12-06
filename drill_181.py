with open("story2.txt", "r") as s:
    print(f"Initial Position: {s.tell()}")
    print(s.read(6))
    print(f"Position after reading: {s.tell()}")
    s.seek(0)
    first_ten = s.read(10)
    print(first_ten)
    

