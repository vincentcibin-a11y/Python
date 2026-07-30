a=[5,1,2,3,2,1]
b=[]
for i in a:
    if a.count(i)>1:
        b.append(i)
print(b[0])