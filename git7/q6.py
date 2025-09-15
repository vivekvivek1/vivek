# Given list
list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]

# Access the innermost list that contains 6000
inner_list = list1[2][2]

# Find the index of 6000
index_6000 = inner_list.index(6000)

# Insert 7000 after 6000
inner_list.insert(index_6000 + 1, 7000)

# Print the final updated list
print("Updated List:")
print(list1)
