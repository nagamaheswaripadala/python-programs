fp=open("abc.txt","w")
fp.write("python programming")
fp.close()

fp=open("abc.txt","r")
print(fp.read())
fp.close()

fp=open("abc.txt","a")
fp.write("this is file demonstration in python programming")
fp.close()

fp=open("abc.txt","r")
print(fp.readlines())
fp.close()
