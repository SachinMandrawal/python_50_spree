# Copy content from one file to another

source = input("Enter source file name (with .txt): ")
destination = input("Enter destination file name (with .txt): ")

try:
    with open(source, "r") as src:
        content = src.read()

    with open(destination, "w") as dest:
        dest.write(content)

    print("\nContent copied successfully from", source, "to", destination)

except FileNotFoundError:
    print("Source file not found! Please check the file name.")
