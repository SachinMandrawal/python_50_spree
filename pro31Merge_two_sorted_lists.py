# Merge two sorted lists

list1 = []
list2 = []

n1 = int(input("How many elements in first sorted list? "))
for i in range(n1):
    num = int(input("Enter number for first list: "))
    list1.append(num)

n2 = int(input("\nHow many elements in second sorted list? "))
for i in range(n2):
    num = int(input("Enter number for second list: "))
    list2.append(num)

# Make sure both lists are sorted
list1.sort()
list2.sort()

merged = []
i = j = 0

# Merge process
while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged.append(list1[i])
        i += 1
    else:
        merged.append(list2[j])
        j += 1

# Add remaining elements
merged.extend(list1[i:])
merged.extend(list2[j:])

print("\nFirst list:", list1)
print("Second list:", list2)
print("Merged sorted list:", merged)
