grade = lambda m: "A" if m>=90 else "B" if 75<=m<=89 else "C" if 60<=m<=74 else "D" if 40<=m<=59 else "Fail"
print(grade(95))  # A
print(grade(82))  # B
print(grade(65))  # C
print(grade(45))  # D
print(grade(25))  # Fail