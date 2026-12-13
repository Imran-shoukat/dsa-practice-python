def find_two_sum(numbers:list[int],target:int)->list[int]:
    left = 0
    right = len(numbers)-1
    while left <= right:
        total = numbers[left]+numbers[right]
        if total == target:
            return [numbers[left],numbers[right]]
        elif total > target:
            right-=1
        else:
            left+=1
lst = [1,3,5,8,11]
print(find_two_sum(lst,9))