# Stack implementation using list

stack = []

while True:
    print("\nOptions:")
    print("1. Push")
    print("2. Pop")
    print("3. Display stack")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        element = input("Enter element to push: ")
        stack.append(element)
        print(element, "pushed to stack.")

    elif choice == 2:
        if len(stack) == 0:
            print("Stack is empty!")
        else:
            print("Popped element:", stack.pop())

    elif choice == 3:
        print("Current stack:", stack)

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please try again.")
