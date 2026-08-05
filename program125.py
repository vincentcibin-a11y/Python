a=input("Enter list with space separated").split(" ")
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)
