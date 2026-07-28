a="my name is cibin and his name is aswin"
b=list(a.split(" "))   
c=[]
for i in b:
   c.append((i, ": ", b.count(i)))
print(list(set(c)))