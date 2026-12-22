
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/train.csv")

# Convert date column into datetime
df["date"] = pd.to_datetime(df["date"])

# Create output folder
os.makedirs("outputs", exist_ok=True)

# 1. Basic dataset information
print("Dataset Shape:", df.shape)
print("\nDate Range:")
print(df["date"].min(), "to", df["date"].max())

print("\nNumber of Stores:", df["store"].nunique())
print("Number of Products:", df["item"].nunique())

# 2. Statistical analysis
print("\nSales Statistics:")
print(df["sales"].describe())

# 3. Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# 4. Daily sales analysis
daily_sales = df.groupby("date")["sales"].sum()

plt.figure(figsize=(14, 5))
plt.plot(daily_sales.index, daily_sales.values)
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/daily_sales.png")
plt.show()

# 5. Monthly sales analysis
monthly_sales = df.set_index("date")["sales"].resample("ME").sum()

plt.figure(figsize=(14, 5))
plt.plot(monthly_sales.index, monthly_sales.values)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.show()

# 6. Store-wise sales analysis
store_sales = df.groupby("store")["sales"].sum()

plt.figure(figsize=(10, 5))
store_sales.plot(kind="bar")
plt.title("Store-wise Total Sales")
plt.xlabel("Store ID")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/store_sales.png")
plt.show()

# 7. Product-wise sales analysis
item_sales = df.groupby("item")["sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(14, 5))
item_sales.plot(kind="bar")
plt.title("Product-wise Total Sales")
plt.xlabel("Product ID")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/product_sales.png")
plt.show()

print("\nEDA completed successfully!")
print("Graphs saved in outputs folder.")
