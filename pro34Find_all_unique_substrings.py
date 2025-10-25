# Find all unique substrings of a string

text = input("Enter a string: ")

substrings = set()  # use set to store unique substrings

for i in range(len(text)):
    for j in range(i + 1, len(text) + 1):
        substrings.add(text[i:j])

print("\nAll unique substrings:")
for s in substrings:
    print(s)
