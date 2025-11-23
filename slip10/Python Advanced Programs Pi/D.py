# d) Read a file line by line and print the word count of each line

filename = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        line_number = 1
        for line in file:
            words = line.split()
            print(f"Line {line_number}: {len(words)} words")
            line_number += 1

except FileNotFoundError:
    print("File not found!")
