"""
83. Remove Duplicates from Sorted List
Easy
Topics
premium lock icon
Companies
Given the head of a sorted linked list, delete all duplicates such that each element appears only once. Return the linked list sorted as well.

Example 1:
Input: head = [1,1,2]
Output: [1,2]

Example 2:
Input: head = [1,1,2,3,3]
Output: [1,2,3]
 
Constraints:

The number of nodes in the list is in the range [0, 300].
-100 <= Node.val <= 100
The list is guaranteed to be sorted in ascending order.
"""

# head = [1, 1, 2]
head = [1, 1, 2, 3, 3]

for i in range(len(head)):
    for j in range(i + 1, len(head) - 1):
        if head[i] == head[j]:
            head.remove(head[j])

print(head)