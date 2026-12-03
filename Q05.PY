text = input("Enter a string: ")

is_palindrome = True
left, right = 0, len(text) - 1

while left < right:
    if text[left] != text[right]:
        is_palindrome = False
        break