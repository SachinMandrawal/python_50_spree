# Sort a list without using sort()

numbers = []

x = int(input("How many numbers do you want to enter? "))

for i in range(x):
    num = int(input("Enter number: "))
    numbers.append(num)

# Bubble sort
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i], numbers[j] = numbers[j], numbers[i]

print("Sorted list:", numbers)
