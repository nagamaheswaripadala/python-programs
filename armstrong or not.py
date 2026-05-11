#import math
n=int(input("enter n value"))
sum=0
org_num=n
while n>0:
    r=n%10
    sum+=r*r*r     #sum+=math.pow(r,3)
    n=n//10
if org_num==sum:
    print("armstrong number")
else:
    print("not armstrong number")
