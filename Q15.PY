sentence = input("Enter a sentence: ")
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")

result = sentence.replace(old_word, new_word)

print(f"Original: {sentence}")
print(f"Updated:  {result}")