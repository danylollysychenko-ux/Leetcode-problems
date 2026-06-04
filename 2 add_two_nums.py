# l1 = [2, 4, 3]
# l2 = [5, 6, 4]
# l1 = [0]
# l2 = [0]

"""
My Solution which is correct but not the way leetcode would want it.
"""
# l1 = [9,9,9,9,9,9,9]
# l2 = [9,9,9,9]

# class Solution:
#     def addTwoNumbers(self, l1, l2):
#         l1.reverse()
#         l2.reverse()
#         l1 = "".join(str(n) for n in l1)
#         l2 = "".join(str(i) for i in l2)

#         if set(l1) == set(l2):
#             a, b = int(l1), int(l2)
#             total = a + b
#             return int(str(total)[::-1])
#         else:
#             a, b = int(l1), int(l2)
#             total = a + b
#             return total

# solution = Solution()
# print(solution.addTwoNumbers(l1, l2))

# This is NeetCode's/ AI's solution which I would need to learn about Node and stuff like that...
# from typing import Optional
# class ListNode:
#     def __init__(self, val = 0, next = None):
#         self.val = val
#         self.next = next

# class Solution:
#     def to_linked_list(self, lst):
#         dummy = ListNode()
#         cur = dummy
#         for val in lst:
#             cur.next = ListNode(val)
#             cur = cur.next

#         return dummy.next
    
#     def to_list(self, node):
#         result = []
#         while node:
#             result.append(node.val)
#             node = node.next
#         return result

#     def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
#         dummy = ListNode()
#         cur = dummy

#         carry = 0
#         while l1 or l2 or carry:
#             v1 = l1.val if l1 else 0
#             v2 = l2.val if l2 else 0 

#             val = v1 + v2 + carry
#             carry = val // 10
#             val = val % 10
#             cur.next = ListNode(val)

#             cur = cur.next
#             l1 = l1.next if l1 else None
#             l2 = l2.next if l2 else None

#         return dummy.next

# l1 = [9,9,9,9,9,9,9]
# l2 = [9,9,9,9]
# l1 = [2, 4, 3]
# l2 = [5, 6, 4]
# l1 = [0]
# l2 = [0]

# solution = Solution()
# l1 = solution.to_linked_list(l1)
# l2 = solution.to_linked_list(l2)
# result = solution.addTwoNumbers(l1, l2)
# print(solution.to_list(result))