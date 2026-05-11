def isAnagram(a,b):
    return sorted(a)==sorted(b)
a=input("enter 1st string")
b=input("enter 2nd string")
print(isAnagram(a,b))
