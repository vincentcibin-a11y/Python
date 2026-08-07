import math
nums=[1,2,3,4]
b=[]
for i in range(len(nums)):
     b.append(math.prod(nums)//nums[i])
print(b)