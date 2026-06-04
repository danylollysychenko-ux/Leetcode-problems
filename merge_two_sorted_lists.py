list1 = [1, 2, 4]
list2 = [1, 3, 4]
# My solution:
# combined_list = []

# for i in range(len(list1)):
#     combined_list.append(list1[i])

# for i in range(len(list2)):
#     combined_list.append(list2[i])

# combined_list.sort()
# print(combined_list)

# AI solution makes sense: 
combined_list = sorted(list1 + list2)
print(combined_list)