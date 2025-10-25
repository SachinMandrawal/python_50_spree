# Binary Search in a sorted list

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# User input
n = int(input("How many elements? "))
arr = []

for i in range(n):
    num = int(input("Enter number: "))
    arr.append(num)

arr.sort()  # Binary search requires sorted list
print("\nSorted list:", arr)

target = int(input("Enter number to search: "))

result = binary_search(arr, target)

if result != -1:
    print(target, "found at index", result)
else:
    print(target, "not found in the list.")
