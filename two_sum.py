# nums = [3, 2, 4]
# target = 6

# My solution:
# for j in range(len(nums)):
#     for k in range(j + 1, len(nums)):
#         if nums[k] + nums[j] == target:
#             print([j, k])

# Interview solution based of AI
nums = [3, 2, 4]
target = 6

seen = {}

for i in range(len(nums)):
    needed = target - nums[i]
    if needed in seen:
        print([seen[needed], i])
        break
    seen[nums[i]] = i
    print(seen)