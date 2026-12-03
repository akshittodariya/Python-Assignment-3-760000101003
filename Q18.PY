sentence = input("Enter a sentence: ")

words = sentence.split()

longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word

print(f"Longest word: {longest}")
print(f"Length: {len(longest)}")