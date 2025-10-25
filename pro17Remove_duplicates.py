# Remove duplicates from a list

numbers = []

x = int(input("How many numbers do you want to enter? "))

for i in range(x):
    num = int(input("Enter number: "))
    numbers.append(num)

unique_numbers = []  # empty list to store unique values

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("\nOriginal list:", numbers)
print("List after removing duplicates:", unique_numbers)
