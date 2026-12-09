a=[10,15,22,7,8,9]
b=[]
c=[]
for i in range(0,6,1):
    if(a[i]%2==0):
        b.append(a[i])
    else:
        c.append(a[i])
print(b,c)
