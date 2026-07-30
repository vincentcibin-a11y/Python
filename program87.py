a=int(input("Enter the first number: "))
if a>0 and (a&(a-1))==0:
    print("The number is a power of 2")
else:   
    print("The number is not a power of 2")