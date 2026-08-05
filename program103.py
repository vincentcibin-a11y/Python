a=[7,1,3,8,9,0]
ecount=0
ocount=0
for i in a:
    if i%2==0:
        ecount=ecount+1
    else:
        ocount=ocount+1
print(ecount)
print(ocount)