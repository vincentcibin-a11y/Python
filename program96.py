a=[5,1,2,3,2,1,2]
longest=0
for i in a:
    if a.count(i)>longest:
        longest=a.count(i)
        j=i
print(j)
