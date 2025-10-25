# Store student details and find toppers

students = {}
n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks

# Find highest marks
highest = max(students.values())

# Find all toppers (in case of tie)
toppers = [name for name, marks in students.items() if marks == highest]

print("\nStudent details:", students)
print("Highest marks:", highest)
print("Topper(s):", ", ".join(toppers))
