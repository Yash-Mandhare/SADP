# c) Word and character count of a given string.

text = input("Enter a string: ")

char_count = len(text)
word_count = len(text.split())

print("Character Count =", char_count)
print("Word Count =", word_count)
