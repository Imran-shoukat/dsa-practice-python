def three_sum(nums: list[int],target: int)->list[int]:
    seen = {}
    for i in range(len(nums)-1):
        x ,y= (nums[i]),(nums[i+1]) 
        com = target - (x+y) 
        if com in seen:
            return [seen[com],nums[i],nums[i+1]]
        else:
            seen[nums[i]] = nums[i]
lst = [1,2,3,4,5]
print(three_sum(lst,11))