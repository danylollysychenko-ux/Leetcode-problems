nums = [1, 2, 3, 4, 5]
first_index = 0
last_index = len(nums) - 1

midpoint = first_index + (last_index - first_index) // 2
print(f"Middle number: {nums[midpoint]}")
print(f"Index of the middle number: {midpoint}")