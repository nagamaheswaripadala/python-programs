n=int(input("enter n value"))
s=0
org_num=n
while n>0:
    r=n%10
    s=s*10+r
    n=n//10
if org_num==s:
    print("n is a palindrome")
else:
    print("n is not a palindrome")
