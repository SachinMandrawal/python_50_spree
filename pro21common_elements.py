# Find common elements between two lists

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

# Find common elements
common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("\nFirst list:", list1)
print("Second list:", list2)
print("Common elements:", common)
