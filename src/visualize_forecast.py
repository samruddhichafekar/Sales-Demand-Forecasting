
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Load datasets
actual = pd.read_csv("dataset/train.csv")
forecast = pd.read_csv("outputs/sales_forecast.csv")

actual["date"] = pd.to_datetime(actual["date"])
forecast["date"] = pd.to_datetime(forecast["date"])

os.makedirs("outputs/charts", exist_ok=True)

# 2. Aggregate historical daily sales
daily_actual = actual.groupby("date")["sales"].sum()

# 3. Aggregate predicted daily sales
daily_forecast = forecast.groupby("date")["predicted_sales"].sum()

# 4. Actual vs Forecast graph
plt.figure(figsize=(14, 6))

recent_actual = daily_actual.tail(90)

plt.plot(
    recent_actual.index,
    recent_actual.values,
    label="Actual Sales",
    linewidth=2
)

plt.plot(
    daily_forecast.index,
    daily_forecast.values,
    label="Predicted Sales",
    linewidth=2
)

plt.axvline(
    forecast["date"].min(),
    linestyle="--",
    label="Forecast Start"
)

plt.title("Actual vs Predicted Sales")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/actual_vs_forecast.png")
plt.show()

# 5. Daily predicted sales
plt.figure(figsize=(14, 5))

plt.plot(
    daily_forecast.index,
    daily_forecast.values,
    marker="o"
)

plt.title("30-Day Daily Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Predicted Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/daily_forecast.png")
plt.show()

# 6. Store-wise predicted sales
store_sales = forecast.groupby("store")["predicted_sales"].sum()

plt.figure(figsize=(10, 5))
store_sales.plot(kind="bar")

plt.title("Store-wise Predicted Sales")
plt.xlabel("Store")
plt.ylabel("Predicted Units")
plt.tight_layout()
plt.savefig("outputs/charts/store_forecast.png")
plt.show()

# 7. Top 10 products by predicted sales
item_sales = (
    forecast.groupby("item")["predicted_sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
item_sales.plot(kind="bar")

plt.title("Top 10 Products by Predicted Sales")
plt.xlabel("Product ID")
plt.ylabel("Predicted Units")
plt.tight_layout()
plt.savefig("outputs/charts/top_products.png")
plt.show()

# 8. Display summary
print("\nFORECAST SUMMARY")

print("\nTotal predicted sales:")
print(round(forecast["predicted_sales"].sum(), 2))

print("\nHighest sales store:")
print(store_sales.idxmax())

print("\nHighest demand product:")
print(item_sales.idxmax())

print("\nForecast visualizations completed!")
print("Charts saved inside outputs/charts/")
