arr=[3,2,4]
target=6
seen={}
for i,num in enumerate(arr):
    needed=target-num
    if needed in seen:
        print([seen[needed],i])
        break
    seen[num]=1
