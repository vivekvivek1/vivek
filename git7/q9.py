# Given list
color_list = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Remove elements at index 0, 4, and 5
# Important: Remove higher indexes first to avoid shifting
del color_list[5]  # Removes 'Yellow'
del color_list[4]  # Removes 'Pink'
del color_list[0]  # Removes 'Red'

# Print the updated list
print("Updated List:")
print(color_list)
