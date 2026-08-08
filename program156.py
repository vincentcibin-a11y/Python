a=[1,1,1,2,2,3]
k=2
dict={}
for i in a:
    dict[i]=a.count(i)
print(sorted(dict,key=dict.get,reverse=True)[:k])