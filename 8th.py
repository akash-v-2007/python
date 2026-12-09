tem=[31,29,34,36,30]
for i in range(0,4,1):
    if(tem[i]<tem[i+1]):
        h=tem[i]
        break
    else:
        h=tem[i+1]
print(h)
