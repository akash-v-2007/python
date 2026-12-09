a=[12,7,9,20,5,8]
b=0
o=0
for i in range(0,6,1):
    if(a[i]%2==0):
        b+=1
    else:
        o+=1
print("no of even",b,"no of odd",o)
