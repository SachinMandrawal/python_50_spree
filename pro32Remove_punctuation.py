# Remove punctuation from a string

punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
text = input("Enter a string: ")

no_punct = ""

for char in text:
    if char not in punctuations:
        no_punct += char

print("\nString without punctuation:")
print(no_punct)
