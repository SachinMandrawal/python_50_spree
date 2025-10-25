# Find all pairs in a list that sum to a target number

numbers = []
n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

target = int(input("Enter target sum: "))

print("\nList:", numbers)
print("Pairs with sum", target, ":")

found = False
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], "+", numbers[j], "=", target)
            found = True

if not found:
    print("No pairs found.")
