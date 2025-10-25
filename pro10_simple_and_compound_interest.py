# Calculate Simple and Compound Interest

p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest (in %): "))
t = float(input("Enter time (in years): "))

# Simple Interest formula
si = (p * r * t) / 100

# Compound Interest formula
ci = p * ((1 + r / 100) ** t) - p

print("\nSimple Interest =", round(si, 2))
print("Compound Interest =", round(ci, 2))
