sentence = input("Enter a sentence: ")

words = sentence.split()

print(f"Words: {words}")
print(f"Number of words: {len(words)}")

for word in words:
    print(word)