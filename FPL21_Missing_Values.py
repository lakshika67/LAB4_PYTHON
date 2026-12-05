import pandas as pd

n = int(input())

data = []

for i in range(n):
    category = input()
    value = input()

    if value == "NA":
        value = None
    else:
        value = float(value)

    data.append([category, value])

df = pd.DataFrame(data, columns=["Category", "Value"])

filled_count = 0

for category in df["Category"].unique():
    mask = (df["Category"] == category) & (df["Value"].isna())

    mean_value = df.loc[
        (df["Category"] == category) & (df["Value"].notna()),
        "Value"
    ].mean()

    count = mask.sum()

    if count > 0 and pd.notna(mean_value):
        df.loc[mask, "Value"] = mean_value
        filled_count += count

print("Missing Values Filled:", filled_count)

averages = df.groupby("Category")["Value"].mean().sort_index()

print("Category Averages:")
for category, average in averages.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)