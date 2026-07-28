a=[4,7,8,1,8,5,4]
for i in a:
    if a.count(i) > 1:
        a.remove(i)
print(a)