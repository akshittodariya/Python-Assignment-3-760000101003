text = input("Enter a string: ")
char = input("Enter the character to check: ")

if text.startswith(char) and text.endswith(char):
    print(f'"{text}" starts and ends with "{char}".')
else:
    print(f'"{text}" does not start and end with "{char}".')