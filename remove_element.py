# class that remove a certain element from a list:
class RemoveElement:
    # Constructor:
    def __init__(self, val:int, nums:list):
        self.val = val
        self.nums = nums

    # Function that removes the element(s)
    def remove_element(self, val, nums) -> int:
        while val in nums:
            nums.remove(val)

        return nums

nums = [3, 2, 2, 3]
val = 3

print(f"Original list: {nums}")
returned_list = RemoveElement(val, nums)
print(returned_list.remove_element(val, nums))
print(f"Value that was removed: {val}\n")

nums = [0,1,2,2,3,0,4,2]
val = 2

print(f"Original list: {nums}")
returned_list = RemoveElement(val, nums)
print(returned_list.remove_element(val, nums))
print(f"Value that was removed: {val}\n")

nums = [0,1,2,2,3,0,4,2]
val = 0

print(f"Original list: {nums}")
returned_list = RemoveElement(val, nums)
print(returned_list.remove_element(val, nums))
print(f"Value that was removed: {val}\n")