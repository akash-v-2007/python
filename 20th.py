a = [101, 105, 102, 105, 103, 101]
b = []

for i in a:
    if i not in b:
        b.append(i)

print("Unique roll numbers:", b)
