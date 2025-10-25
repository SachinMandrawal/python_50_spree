# Count frequency of elements in a list using dictionary

numbers = []

x = int(input("How many numbers do you want to enter? "))

for i in range(x):
    num = int(input("Enter number: "))
    numbers.append(num)

# Create an empty dictionary
frequency = {}

# Count occurrences
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("\nList:", numbers)
print("Frequency of elements:")
for key, value in frequency.items():
    print(key, ":", value)
