x = int(input("Enter a number: "))
reverse_num = 0
temp = x

while temp > 0:
    digit = temp % 10         # Extract last digit
    reverse_num = reverse_num * 10 + digit  # Append digit
    temp = temp // 10         # Remove last digit

print("Reversed number:", reverse_num)
