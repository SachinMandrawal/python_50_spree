import pandas as pd

# Read CSV file
filename = input("Enter CSV file name (with .csv extension): ")

try:
    data = pd.read_csv(filename)

    print("\n--- Marks Data ---")
    print(data)

    # Calculate total marks for each student
    data["Total"] = data.iloc[:, 1:].sum(axis=1)

    # Calculate mean and median of total marks
    mean_marks = data["Total"].mean()
    median_marks = data["Total"].median()

    # Find top 3 students
    top3 = data.sort_values(by="Total", ascending=False).head(3)

    print("\n--- Analysis ---")
    print(f"Mean of total marks: {mean_marks}")
    print(f"Median of total marks: {median_marks}")

    print("\nTop 3 Students:")
    print(top3[["Name", "Total"]])

except FileNotFoundError:
    print("File not found! Please check the file name.")
