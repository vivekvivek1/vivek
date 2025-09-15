# Given lists
list1 = [10, 20, 30]
list2 = [40, 50, 60]

# Extend list2 by adding elements of list1 without using append()
list2 += list1  # This concatenates list1 at the end of list2

# Print the updated list2
print("Extended List:")
print(list2)
