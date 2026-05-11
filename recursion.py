def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
n=int(input("enter n value"))
f=fact(n)
print(f)
