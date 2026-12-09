roll=[101,105,102,108,103]
a=int(input("Enter the roll number :"))
b=0
for i in range(0,5,1):
    if(a==roll[i]):
        print(i)
        b+=1
if(b==0):
    print("not found")
