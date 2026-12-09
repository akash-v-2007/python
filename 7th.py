tem=[31,29,34,36,30]
for i in range(0,4,1):
    if(tem[i]<tem[i+1]):
        h=tem[i+1]
    else:
        h=tem[i]
print(h)
