import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

labels = []
sales = []

for i in range(n):
    label = input()
    amount = float(input())

    labels.append(label)
    sales.append(amount)

df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales")
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total_sales = df["Sales"].sum()
max_label = df.loc[df["Sales"].idxmax(), "Label"]

print(f"Total Sales: {total_sales:.2f}")
print("Highest Sales Label:", max_label)