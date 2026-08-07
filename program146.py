nums = [1,1,1,2,2,3]
k = 2

b = {}

for i in nums:
    b[i] = nums.count(i)

result = sorted(b, key=b.get, reverse=True)

print(result[:k])