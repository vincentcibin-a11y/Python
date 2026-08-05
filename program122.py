a="a man, a plan,a canal: panama"
b=list(a)
for i in b:
    if i==", ,:":
        b.remove(i)
print(b)
if b==b[::-1]:
    print("palindrome")
else:
    print("Not palindrome")