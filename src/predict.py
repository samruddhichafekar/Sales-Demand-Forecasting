
import pandas as pd
import numpy as np
import joblib
import os
from collections import defaultdict

# Load trained model
model = joblib.load("models/forecasting_model.pkl")

# Load historical data
data = pd.read_csv("dataset/train.csv")
data["date"] = pd.to_datetime(data["date"])

# Forecast configuration
FORECAST_DAYS = 90

last_date = data["date"].max()

print("Last historical date:", last_date.date())

# Store historical sales for every store-item combination
history = defaultdict(list)

for row in data.itertuples(index=False):
    history[(row.store, row.item)].append(row.sales)

# Feature columns used during training
features = [
    "store", "item", "year", "month", "day",
    "day_of_week", "is_weekend", "week_of_year",
    "lag_1", "lag_7", "lag_14", "lag_28",
    "rolling_mean_7", "rolling_mean_28"
]

forecast_records = []

# Generate recursive predictions
for day in range(1, FORECAST_DAYS + 1):

    current_date = last_date + pd.Timedelta(days=day)

    for store in sorted(data["store"].unique()):

        for item in sorted(data["item"].unique()):

            sales_history = history[(store, item)]

            row = {
                "store": store,
                "item": item,
                "year": current_date.year,
                "month": current_date.month,
                "day": current_date.day,
                "day_of_week": current_date.day_of_week,
                "is_weekend": int(current_date.day_of_week >= 5),
                "week_of_year": current_date.isocalendar().week,
                "lag_1": sales_history[-1],
                "lag_7": sales_history[-7],
                "lag_14": sales_history[-14],
                "lag_28": sales_history[-28],
                "rolling_mean_7": np.mean(sales_history[-7:]),
                "rolling_mean_28": np.mean(sales_history[-28:])
            }

            input_data = pd.DataFrame([row], columns=features)

            predicted_sales = float(model.predict(input_data)[0])

            # Prevent negative demand predictions
            predicted_sales = max(0, predicted_sales)

            forecast_records.append({
                "date": current_date,
                "store": store,
                "item": item,
                "predicted_sales": predicted_sales
            })

            # Add prediction to history for next forecast day
            sales_history.append(predicted_sales)


# Save 90-day forecast
forecast_df = pd.DataFrame(forecast_records)

os.makedirs("outputs", exist_ok=True)

forecast_df.to_csv(
    "outputs/sales_forecast.csv",
    index=False
)

print("\n90-Day Forecast Generated Successfully!")

print("Forecast period:",
      forecast_df["date"].min().date(),
      "to",
      forecast_df["date"].max().date())

print("Total forecast records:", len(forecast_df))

print("Total predicted sales:",
      round(forecast_df["predicted_sales"].sum(), 2))

print("\nForecast saved inside outputs/sales_forecast.csv")
