with open("students.txt", "w") as s:
    ls = ["akshay", "raj", "om", "jay", "param"]
    for i in range(len(ls)):
        s.writelines(ls[i] + "\n")

with open("students.txt", "r") as t: 
    text = t.readlines()
    print(text)

for l in text:
    print(l)      