# Simple text-based login system

# Step 1: Store username and password
username = input("Set your username: ")
password = input("Set your password: ")

print("\nAccount created successfully!\n")

# Step 2: Login
user = input("Enter username: ")
pwd = input("Enter password: ")

if user == username and pwd == password:
    print("Login successful! Welcome", username)
else:
    print("Invalid username or password! Please try again.")
