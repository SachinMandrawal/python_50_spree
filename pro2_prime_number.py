x = int(input("Enter a number: "))

# Prime numbers are greater than 1
if x > 1:
    for i in range(2, int(x ** 0.5) + 1):
        if x % i == 0:
            print(x, "is not a prime number.")
            break
    else:
        print(x, "is a prime number.")
else:
    print(x, "is not a prime number.")
