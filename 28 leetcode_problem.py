# str = "sadbutsad"
# find = "sad"

# # str = "leetcode"
# # find = "leeto"

str = "leetcode"
find = "code"

# def first_index_of_word(str, find):
#     for index, value in enumerate(str):
#         if find in str:
#             return str.index(find)

#         else:
#             return -1
        

# print(first_index_of_word(str, find))

# One of the AI solutions:
# def first_index_of_word(haystack, needle):
#     if needle in haystack:
#         return haystack.index(needle)
#     return -1

# print(first_index_of_word(str, find))

# Leetcode prefered solution:
# def first_index_of_word(haystack, needle):
#     n, m = len(haystack), len(needle)
#     for i in range(n - m + 1):
#         if haystack[i:i+m] == needle:
#             return i
#     return -1

# print(first_index_of_word(str, find))