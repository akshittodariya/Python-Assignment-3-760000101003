# Create a list
numbers = [10, 50, 30, 70, 40, 60]

# Remove duplicates and sort the list
unique_numbers = list(set(numbers))
unique_numbers.sort()

# Find the second-largest element
second_largest = unique_numbers[-2]

# Display the result
print("Second largest element:", second_largest)