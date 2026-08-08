s=input("Enter first string: ")
t=input("Enter second string: ")
a=list(s)
b=list(t)
a.sort()
b.sort()
if a==b:
    print("Anagrams")
else:
    print("Not Anagrams")