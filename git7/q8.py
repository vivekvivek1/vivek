# Given list
list1 = [5, 10, 15, 20, 25, 50, 20]

# Check if 20 is in the list
if 20 in list1:
    # Find the index of the first occurrence of 20
    index = list1.index(20)
    
    # Replace the value at that index with 200
    list1[index] = 200

# Print the updated list
print("Updated List:")
print(list1)
