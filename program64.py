a=[2,1,5,3,9,5,6,7,8,9]
largest=0
sl=0
for i in a:
    if i>largest:
        largest=i
for j in a:
    if j>sl and j!=largest:
        sl=j
print(sl)