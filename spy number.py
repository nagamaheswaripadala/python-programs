n=int(input("enter n value"))
sum=0
product=1
while n>0:
    r=n%10
    sum+=r
    product*=r
    n=n//10
if sum==product:
    print("n is a spy number")
else:
    print("n is not a spy number")
