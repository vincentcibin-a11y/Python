n=int(input("Enter a number: "))
a=n
s=0
while a>0:
    r=a%10
    s=s+r*r*r
    a=a//10
if s==n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")