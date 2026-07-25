a="programming"
b=list(a)
c=[]
for i in b:
    if  b.count(i)<2:
        c.append(i)
print(c[0])