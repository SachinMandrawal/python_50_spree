import matplotlib.pyplot as plt

# Ask number of users
n = int(input("How many users? "))

fruits = []

# Take favorite fruit input from each user
for i in range(n):
    fruit = input(f"Enter favorite fruit of user {i+1}: ").capitalize()
    fruits.append(fruit)

# Count frequency of each fruit
fruit_count = {}
for fruit in fruits:
    fruit_count[fruit] = fruit_count.get(fruit, 0) + 1

# Plot bar chart
plt.bar(fruit_count.keys(), fruit_count.values(), color='skyblue')

plt.title("Favorite Fruits of Users")
plt.xlabel("Fruit Name")
plt.ylabel("Number of Votes")

plt.show()
