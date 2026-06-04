# remove duplicates from a sorted array:

# nums = [1, 1, 2]
nums = [0,0,1,1,1,2,2,3,3,4]
# I did not read the problem correctly whoops:
list_without_duplicates = set()
returned_list = []

def remove_duplicates(nums, list_without_duplicates, returned_list):
    for i in range(len(nums)):
        list_without_duplicates.add(nums[i])

    for value in list_without_duplicates:
        returned_list.append(value)

    return len(returned_list)

print(remove_duplicates(nums, list_without_duplicates, returned_list))

# AI solution to count the number of numbers that remain in the array
# I actually understand this!

# def remove_duplicates(nums):
#     k = 1
#     for i in range(1, len(nums)):
#         if nums[i] != nums[i - 1]:
#             nums[k] = nums[i]
#             k += 1
#     return k

# print(remove_duplicates(nums))