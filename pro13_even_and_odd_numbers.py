# Print all even and odd numbers in a range

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

print("\nEven numbers:")
for i in range(start, end + 1):
    if i % 2 == 0:
        print(i, end=" ")

print("\n\nOdd numbers:")
for i in range(start, end + 1):
    if i % 2 != 0:
        print(i, end=" ")
