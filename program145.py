a=[4,3,2,7,8,2,3,1]
b=[]
for i in a:
    if a.count(i)>1:
        b.append(i)

print(list(set(b)))
