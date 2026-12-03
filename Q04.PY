text = input("Enter a string: ")

reversed_text = ""
for ch in text:
    reversed_text = ch + reversed_text   

print(f"Reversed string: {reversed_text}")