with open("log.txt", "r+") as l:
    print(l.read(7))
    print(f"Position: {l.tell()}")
    l.seek(12)
    print(f"Position after seek: {l.tell()}")
    l.truncate(20)
    l.seek(0)
    print(l.read())
          
