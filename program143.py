a=[100,4,200,1,3,2]
b=[]
for i in a:
  while i+1 in a:
        b.append(i)
print(b)