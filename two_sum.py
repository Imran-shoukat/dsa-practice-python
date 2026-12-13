def two_sum(nums,target):
	nums_idx = {}
	for i,n in enumerate(nums):
		compliment = target-n
		if compliment in nums_idx:
			return [nums_idx[compliment],i]
		else:
			nums_idx[n]=i

n= [1,2,3,4,5]
target = 7
print(two_sum(n,target))

#by sets
def two_sum(nums,target):
	seen = set()
	for num in nums:
		compliment = target-num
		if compliment in seen:
			return [compliment,num]
		else:
			seen.add(num)

n= [1,2,3,4,5]
target = 5
print(two_sum(n,target))

