# Count lines, words, and characters in a text file

filename = input("Enter file name (with .txt extension): ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

        line_count = len(lines)
        word_count = 0
        char_count = 0

        for line in lines:
            words = line.split()
            word_count += len(words)
            char_count += len(line)

        print("\nTotal lines:", line_count)
        print("Total words:", word_count)
        print("Total characters:", char_count)

except FileNotFoundError:
    print("File not found! Please check the file name.")
