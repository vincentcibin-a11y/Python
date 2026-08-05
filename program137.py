a=[1,2,3,0]
b=[]
for i in a:
    if a.count(i)>1:
            b.append("True")
if "True" in b:
      print("True")
else:
      print("Not true")