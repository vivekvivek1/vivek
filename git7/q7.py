# Given nested list
list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]

# Sublist to add
sub_list = ["h", "i", "j"]

# Access the innermost list: ["f", "g"]
# Step-by-step breakdown:
# list1[2] -> ["c", ["d", "e", ["f", "g"], "k"], "l"]
# list1[2][1] -> ["d", "e", ["f", "g"], "k"]
# list1[2][1][2] -> ["f", "g"]
inner_list = list1[2][1][2]

# Extend the inner list with the sublist
inner_list.extend(sub_list)

# Print the updated list
print("Updated List:")
print(list1)
