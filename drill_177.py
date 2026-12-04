with open("story.txt", "w") as s:
    lines = ["i like stories", "marvel has good stories", "harry potter is a good novel", "kids like stories", "elders also like stories"]
    for i in range(len(lines)):
        s.writelines(lines[i] + "\n")
        i += 1

with open("story.txt", "r") as t:
    text = t.readlines()
    print(text)

print(len(text))
for i in text:
    print(i)
