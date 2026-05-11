def addsum(n,t):
    for i in range(len(n)):
        for j in range(i,len(n)):
            if(n[i]+n[j]==t):
                return i,j
l=list(map(int,input("enter elements with space").split()))
t=int(input("enter target"))
print(addsum(l,t))     
        
