def missing_number(nums: list[int]) -> int:
    n = len(nums)

    expected = n * (n + 1) // 2
    actual = sum(nums)

    return expected - actual
nums = [0,1,2,4,5]
print(missing_number(nums))