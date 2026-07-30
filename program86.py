a=[2,3,2,5,3,3]
b=[]
c=[]
for i in a:
    b.append({i:a.count(i)})
for i in b:
    if i not in c:
        c.append(i)
print(c)

       
        