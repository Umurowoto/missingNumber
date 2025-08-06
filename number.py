def missing_number(nums):
    n = len(nums)
    total = n * (n + 1) // 2   # expected sum for numbers [0..n]
    return total - sum(nums)
print(missing_number([3, 0, 1, 4, 5]))  
