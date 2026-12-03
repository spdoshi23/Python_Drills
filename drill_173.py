f = open("student.txt", 'w')
f.write("Name: Shubham \nCourse: Computer Science \nCollege: BMSCE")
f.close()

f = open("student.txt", 'r')
text = f.read()
print(text)
f.close()

