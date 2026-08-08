a=[1,2,2,1]
b=[2,2]
c=[]
for i in a:
    if i in b:
        if i not in c:
          c.append(i)
print(c)