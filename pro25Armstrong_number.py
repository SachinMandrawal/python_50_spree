# Check if a number is an Armstrong number

num = int(input("Enter a number: "))
temp = num
sum = 0

# Count digits
digits = len(str(num))

# Calculate sum of each digit raised to the power of digits
while temp > 0:
    digit = temp % 10
    sum += digit ** digits
    temp //= 10

# Check condition
if sum == num:
    print(num, "is an Armstrong number.")
else:
    print(num, "is not an Armstrong number.")
