# Find frequency of each word in a file

filename = input("Enter file name (with .txt extension): ")

try:
    with open(filename, "r") as file:
        text = file.read()

        words = text.split()
        frequency = {}

        for word in words:
            word = word.lower().strip(".,!?;:")  # clean punctuation
            frequency[word] = frequency.get(word, 0) + 1

        print("\nWord Frequency:\n")
        for word, count in frequency.items():
            print(word, ":", count)

except FileNotFoundError:
    print("File not found! Please check the file name.")
