# A mixed list with different types of data
mixed_list = [
    100,
    "hello",
    {"name": "Alice", "age": 20, "grade": "A"},
    [1, 2, 3],
    {"name": "Bob", "age": 22, "grade": "B"},
    3.14,
    {"name": "Eve", "age": 19, "grade": "A+"},
    None
]

# Create an empty list to store student details
student_details = []

# Loop through each item in the mixed list
for item in mixed_list:
    # Check if the item is a dictionary
    if type(item) == dict:
        # Check if it has the required keys for a student
        if "name" in item and "age" in item and "grade" in item:
            # Add it to the student_details list
            student_details.append(item)

# Print the student details
print("List of Students:")
for student in student_details:
    print("Name:", student["name"], "| Age:", student["age"], "| Grade:", student["grade"])
