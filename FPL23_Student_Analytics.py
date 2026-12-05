import pandas as pd

n = int(input())

data = []

for i in range(n):
    name = input()
    marks1 = float(input())
    marks2 = float(input())
    marks3 = float(input())
    attendance = float(input())

    average = (marks1 + marks2 + marks3) / 3

    status = "Pass" if (
        marks1 >= 40 and marks2 >= 40 and marks3 >= 40
        and attendance >= 75
    ) else "Fail"

    data.append([
        name, marks1, marks2, marks3,
        attendance, average, status
    ])

df = pd.DataFrame(data, columns=[
    "Name", "Subject1", "Subject2", "Subject3",
    "Attendance", "Average", "Result"
])

class_average = df["Average"].mean()
topper = df.loc[df["Average"].idxmax(), "Name"]
pass_count = (df["Result"] == "Pass").sum()

failed_students = df.loc[
    df["Result"] == "Fail", "Name"
].tolist()

print(f"Class Average: {class_average:.2f}")
print("Highest Average Student:", topper)
print("Number of Passed Students:", pass_count)

if failed_students:
    print("Failed Students:", ", ".join(failed_students))
else:
    print("Failed Students: None")

df.to_csv("student_report.csv", index=False)

print("\nStudent Report:")
print(df.to_string(index=False, formatters={
    "Average": "{:.2f}".format
}))