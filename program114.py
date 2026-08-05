a=input("Enter the word with space seperated").split(" ")
b=[]
for i in a:
    if i not in b:
        b.append(i)
        print(i,a.count(i))
