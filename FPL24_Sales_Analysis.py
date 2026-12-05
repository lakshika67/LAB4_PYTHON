import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    product = input()
    category = input()
    quantity = int(input())
    price = float(input())

    revenue = quantity * price

    data.append([product, category, quantity, price, revenue])

df = pd.DataFrame(data, columns=[
    "Product", "Category", "Quantity", "UnitPrice", "Revenue"
])

total_revenue = df["Revenue"].sum()

product_revenue = df.groupby("Product")["Revenue"].sum()
highest_product = sorted(
    product_revenue[product_revenue == product_revenue.max()].index
)[0]

category_revenue = df.groupby("Category")["Revenue"].sum().sort_index()

print(f"Total Revenue: {total_revenue:.2f}")
print("Highest Revenue Product:", highest_product)

print("Category Revenue:")
for category, revenue in category_revenue.items():
    print(f"{category}: {revenue:.2f}")

df.to_csv("category_report.csv", index=False)

plt.figure(figsize=(8, 5))
sns.barplot(
    x=category_revenue.index,
    y=category_revenue.values
)
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()