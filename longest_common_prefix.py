# Longest common prefix:


# strs = ["dog","racecar","car"]
prefix = []
second_index = 0

# while True:
#     try:
#         char = strs[0][second_index]

#         for word in strs:
#             if word[second_index] != char:
#                 print("".join(prefix))
#                 exit()

#         prefix.append(char)

#         second_index += 1

#     except IndexError:
#         break


# print("".join(prefix))

# class Solution:
#     def longestCommonPrefix(self, strs: list[str]) -> str:
#         if not strs:
#             return ""

#         for i in range(len(strs[0])):
#             char = strs[0][i]

#             for word in strs:
#                 if i == len(word) or word[i] != char:
#                     return strs[0][:i]

#         return strs[0]

# strs = ["flower", "flow", "flight"]
# run = Solution()
# print(run.longestCommonPrefix(strs))