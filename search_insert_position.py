# written without a class:
# def insert_position(nums:list, target:int):
#     first_index = 0
#     last_index = len(nums) - 1

#     while first_index <= last_index:
#         midpoint = first_index + (last_index - first_index) // 2
#         midpoint_value = nums[midpoint]

#         if midpoint_value == target:
#             return midpoint

#         elif target < midpoint_value:
#             last_index = midpoint - 1

#         else:
#             first_index = midpoint + 1

#     return first_index

# nums = [1, 2, 3, 4, 5]
# target = 3

# print(insert_position(nums, target))

# written with a class:

class SearchInsertPosition:
    def __init__(self, nums:list, target:int):
        self.nums = nums
        self.target = target

    def insert_position(self) -> int:
        first_index = 0
        last_index = len(self.nums) - 1

        while first_index <= last_index:
            midpoint = first_index + (last_index - first_index) // 2
            midpoint_value = self.nums[midpoint]

            if midpoint_value == self.target:
                return midpoint

            elif self.target < midpoint_value:
                last_index = midpoint - 1

            else:
                first_index = midpoint + 1

        return first_index
    
nums = [1, 3, 5, 6]
target = 4

searcher = SearchInsertPosition(nums, target)
print(searcher.insert_position())