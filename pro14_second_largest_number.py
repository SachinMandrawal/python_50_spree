# Find the second largest number in a list

numbers = []

n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

# Remove duplicates (optional)
numbers = list(set(numbers))

# Sort the list
numbers.sort()

if len(numbers) < 2:
    print("There is no second largest number.")
else:
    print("Second largest number is:", numbers[-2])
