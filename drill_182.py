with open("info.txt", "r+") as i:
    i.seek(0)
    i.truncate(14)
    print(i.read())