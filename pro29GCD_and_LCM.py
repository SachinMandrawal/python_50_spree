# Find GCD and LCM of two numbers

def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def find_lcm(a, b):
    return (a * b) // find_gcd(a, b)

# User input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd = find_gcd(a, b)
lcm = find_lcm(a, b)

print("\nGCD of", a, "and", b, "is:", gcd)
print("LCM of", a, "and", b, "is:", lcm)
