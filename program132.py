text=list('A man, a plan,a canal:Panama')
for i in text:
     if i==" " or ":" or ",":
          text.remove(" ")
          text.remove(":")
          text.remove(",")
b=[]
for i in text:
     b.append(i.lower())
print(b)
if b==b[::-1]:
     print("Palindrome")
else:
    print("Not Palindrome")
