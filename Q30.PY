# Create a list
numbers = [10, 15, 20, 25, 30, 35, 40, 45]

# Initialize counters
even = 0
odd = 0

# Count even and odd elements
for i in numbers:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

# Display the results
print("Number of even elements:", even)
print("Number of odd elements:", odd)