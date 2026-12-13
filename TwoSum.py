class Solution:
        def two_sum(self,nums: list[int] , target: int)->list[int]:
            seen_number: dict[int,int] = {} #num:idx
            for index,num in enumerate(nums):
 
                complement = target-num
                if complement in seen_number:
                    return [seen_number[complement],num]
                seen_number[num]=index
  
            return []
nums = [2,4,6,8,7]
s = Solution()
print(s.two_sum(nums,12))
        