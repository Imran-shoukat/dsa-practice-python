def bubble_sort(nums: list[int]) -> list[int]:
    n = len(nums)
    for i in range(n): 
        for j in range(n-1): 
            if nums[j] > nums[j+1]: 
                temp = nums[j]
                nums[j] = nums[j+1]
                nums[j+1] = temp
               
    return nums
nums = [4,3,2,1]
print(bubble_sort(nums))