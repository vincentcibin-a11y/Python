n=int(input("Enter the number of elements"))
b=[]
for i in range(0,n):
    b.append(int(input()))
for i in range(b[0],b[len(b)-1]):
    if i not in b:
        print(i)