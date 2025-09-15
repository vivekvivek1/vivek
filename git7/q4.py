# Step 1: Create a list of flower names
flowers = [
    "Rose",
    "Peony",
    "Orchids",
    "Snowdrop",
    "Calendula",
    "Aster",
    "Tulips",
    "Bluebell",
    "Sunflower"
]

# Step 2: Print the original list
print("Original Flower List:")
for i, flower in enumerate(flowers, start=1):
    print(f"{i}) {flower}")

# Step 3: Reverse the list
flowers.reverse()  # This reverses the list in place

# Step 4: Print the reversed list
print("\nReversed Flower List:")
for i, flower in enumerate(flowers, start=1):
    print(f"{i}) {flower}")
