# Create a dictionary of words and meanings
dictionary = {
    "python": "a high-level programming language",
    "variable": "a name that stores a value",
    "loop": "a sequence of instructions that repeats",
    "function": "a block of reusable code",
    "string": "a sequence of characters"
}

# User lookup
word = input("Enter a word to find its meaning: ").lower()

if word in dictionary:
    print(f"{word.capitalize()}: {dictionary[word]}")
else:
    print("Sorry, that word is not in the dictionary.")
