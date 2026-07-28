a=input("Enter numbers")
a=list(a)
a.sort()
i=int(a[0])
while(i<=int(a[-1])):
    if i not in a:
        print(i)
    i+=1

    
        