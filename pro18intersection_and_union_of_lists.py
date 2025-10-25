# Find intersection and union of two lists

list1 = []
list2 = []

n1 = int(input("How many elements in first list? "))
for i in range(n1):
    num = int(input("Enter number for first list: "))
    list1.append(num)

n2 = int(input("\nHow many elements in second list? "))
for i in range(n2):
    num = int(input("Enter number for second list: "))
    list2.append(num)

# Find intersection (common elements)
intersection = []
for num in list1:
    if num in list2 and num not in intersection:
        intersection.append(num)

# Find union (all unique elements)
union = list1.copy()
for num in list2:
    if num not in union:
        union.append(num)

print("\nFirst List:", list1)
print("Second List:", list2)
print("Intersection:", intersection)
print("Union:", union)
