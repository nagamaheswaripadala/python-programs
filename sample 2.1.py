with open("sample2.txt","w+") as f:
    f.writelines(["first","second","third"])
    f.seek(0)
    print(f.read())
    f.seek(0)
    print()
    print(f.readlines())
