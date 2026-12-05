import pandas as pd

n = int(input())

data = []

for i in range(n):
    name = input()
    marks = int(input())
    attendance = int(input())

    data.append([name, marks, attendance])

df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Eligible Students:", len(eligible))