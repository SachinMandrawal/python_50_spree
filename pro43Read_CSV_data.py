import csv

filename = input("Enter CSV file name (with .csv extension): ")

try:
    with open(filename, "r") as file:
        reader = csv.reader(file)
        header = next(reader)  # skip header row

        print("\nTotal Marks of Students:\n")

        for row in reader:
            name = row[0]
            marks = list(map(int, row[1:]))  # convert marks to integers
            total = sum(marks)
            print(f"{name}: {total}")

except FileNotFoundError:
    print("File not found! Please check the file name.")
