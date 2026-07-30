a=input("Enter the string")
c=input("Enter another string")
count=0
b=list(a)
d=list(c)
for i in b:
    if i in c:
        count=count+1
if count==len(a):
    print("Anagram")
else:
    print("Not anagram")

