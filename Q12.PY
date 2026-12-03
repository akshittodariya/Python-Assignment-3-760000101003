text = input("Enter a string: ")
target = input("Enter the character to find: ")

first = text.find(target)
last = text.rfind(target)

if first == -1:
    print(f"'{target}' not found in the string.")
else:
    print(f"First occurrence at index: {first}")
    print(f"Last occurrence at index: {last}")