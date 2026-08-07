a=["eat","tea","tan","ate","nat","bat"]
b=[]
for i in a:
    if a.count(sorted(i))>1:
        b.append(i)
print(b)