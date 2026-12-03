# Create an original list
list1 = [10, 20, 30, 40, 50]

# Using copy() method
list2 = list1.copy()

# Using direct assignment
list3 = list1

# Modify the copied list
list2.append(60)

# Modify the assigned list
list3.append(70)

# Display all lists
print("Original list:", list1)
print("Copied list:", list2)
print("Assigned list:", list3)