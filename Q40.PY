# Create two lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

# Find common elements
common = []

for i in list1:
    if i in list2:
        common.append(i)

# Display common elements
print("Common elements:", common)