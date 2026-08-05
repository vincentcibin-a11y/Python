a=input("Enter the list with space seperated").split()
largest=int(max(a))
sl=0
for i in a:
    if int(i)>sl and int(i)!=largest:
        sl=int(i)
print(sl)