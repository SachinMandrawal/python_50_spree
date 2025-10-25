from collections import deque

# Queue implementation using deque
queue = deque()

while True:
    print("\nOptions:")
    print("1. Enqueue (Add element)")
    print("2. Dequeue (Remove element)")
    print("3. Display queue")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        element = input("Enter element to add: ")
        queue.append(element)
        print(element, "added to the queue.")

    elif choice == 2:
        if not queue:
            print("Queue is empty!")
        else:
            print("Removed element:", queue.popleft())

    elif choice == 3:
        print("Current queue:", list(queue))

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please try again.")
