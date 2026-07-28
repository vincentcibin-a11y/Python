a=input("Enter list with space separated")
a=a.split()
b=[]
k=int(input("How many elements to shift"))
for i in range(k+1,len(a)):
    b.append(a[i])
for j in range(0,k+1):
    b.append(a[j])
print(b)