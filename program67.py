a=input("Enter number with space separated")
b=a.split()
for i in range(int(b[0]),int(b[len(b)-1])):
    for j in b:
        if i!=j:
            print(j,end=" ")