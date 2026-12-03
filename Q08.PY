text = input("Enter a string: ")

result = ""
for ch in text:
    if ch == " ":
        result += "-"
    else:
        result += ch

print(f"Result: {result}")