with open("abc1.txt","w+") as f:
    f.write("python programming")
    f.seek(0)
    print(f.read())
    print(f.tell())
    f.seek(0)
    print(f.read())
    f.seek(6)
    print(f.read())
    print(f.tell())
    
