import pandas as pd
import os

# 1. Load dataset
df = pd.read_csv("dataset/train.csv")

print("Dataset loaded successfully!")

# 2. Convert date into datetime
df["date"] = pd.to_datetime(df["date"])

# 3. Sort data by store, item and date
df = df.sort_values(["store", "item", "date"]).reset_index(drop=True)

# 4. Extract date-based features
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.day_of_week
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)
df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)

# 5. Create lag features
grouped_sales = df.groupby(["store", "item"])["sales"]

df["lag_1"] = grouped_sales.shift(1)
df["lag_7"] = grouped_sales.shift(7)
df["lag_14"] = grouped_sales.shift(14)
df["lag_28"] = grouped_sales.shift(28)

# 6. Create rolling average features
df["rolling_mean_7"] = grouped_sales.transform(
    lambda x: x.shift(1).rolling(window=7).mean()
)

df["rolling_mean_28"] = grouped_sales.transform(
    lambda x: x.shift(1).rolling(window=28).mean()
)

# 7. Remove rows with missing feature values
df = df.dropna().reset_index(drop=True)

# 8. Create output directory
os.makedirs("dataset/processed", exist_ok=True)

# 9. Save processed dataset
df.to_csv(
    "dataset/processed/processed_data.csv",
    index=False
)

# 10. Display results
print("\nFeature Engineering Completed!")

print("\nProcessed Dataset Shape:")
print(df.shape)

print("\nFinal Columns:")
print(df.columns.tolist())

print("\nFirst Five Records:")
print(df.head())

print("\nProcessed dataset saved successfully!")
