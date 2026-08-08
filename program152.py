a=[3,0,1]
a.sort()
for i in range(a[0],a[-1]+1):
    if i not in a:
        print(i)
    