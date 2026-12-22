
from flask import Flask, render_template, jsonify, send_file, request
import pandas as pd
import os

app = Flask(__name__)


# =====================================
# LOAD DATASETS
# =====================================

actual_data = pd.read_csv("dataset/train.csv")
forecast_data = pd.read_csv("outputs/sales_forecast.csv")

actual_data["date"] = pd.to_datetime(actual_data["date"])
forecast_data["date"] = pd.to_datetime(forecast_data["date"])


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():

    total_actual_sales = int(actual_data["sales"].sum())

    total_forecast_sales = round(
        forecast_data["predicted_sales"].sum(), 2
    )

    highest_store = int(
        forecast_data.groupby("store")["predicted_sales"]
        .sum().idxmax()
    )

    highest_product = int(
        forecast_data.groupby("item")["predicted_sales"]
        .sum().idxmax()
    )

    return render_template(
        "index.html",
        total_actual_sales=total_actual_sales,
        total_forecast_sales=total_forecast_sales,
        highest_store=highest_store,
        highest_product=highest_product,
        stores=sorted(forecast_data["store"].unique()),
        items=sorted(forecast_data["item"].unique())
    )


# =====================================
# 1. DAILY FORECAST API
# =====================================

@app.route("/api/daily-forecast")
def daily_forecast():

    data = forecast_data.copy()

    days = int(request.args.get("days", 30))

    if days not in [7, 30, 90]:
        return jsonify({"error": "Invalid forecast period"}), 400

    selected_dates = sorted(data["date"].unique())[:days]

    data = data[data["date"].isin(selected_dates)]

    store = request.args.get("store", "all")
    item = request.args.get("item", "all")

    if store != "all":
        data = data[data["store"] == int(store)]

    if item != "all":
        data = data[data["item"] == int(item)]

    daily = (
        data.groupby("date")["predicted_sales"]
        .sum()
        .reset_index()
    )

    return jsonify({
        "dates": daily["date"].dt.strftime("%Y-%m-%d").tolist(),
        "sales": daily["predicted_sales"].round(2).tolist(),
        "total_sales": round(data["predicted_sales"].sum(), 2)
    })


# =====================================
# 2. DOWNLOAD FORECAST CSV
# =====================================


@app.route("/download")
def download_forecast():

    store = request.args.get("store", "all")
    item = request.args.get("item", "all")
    days = int(request.args.get("days", 90))

    df = pd.read_csv("outputs/sales_forecast.csv")
    df["date"] = pd.to_datetime(df["date"])

    # Apply forecast days
    df = df.sort_values("date")
    forecast_dates = sorted(df["date"].unique())[:days]
    df = df[df["date"].isin(forecast_dates)]

    # Apply store filter
    if store != "all":
        df = df[df["store"] == int(store)]

    # Apply product filter
    if item != "all":
        df = df[df["item"] == int(item)]

    # Create CSV response
    from io import BytesIO

    output = BytesIO()
    output.write(df.to_csv(index=False).encode("utf-8"))
    output.seek(0)

    return send_file(
        output,
        mimetype="text/csv",
        as_attachment=True,
        download_name="filtered_sales_forecast.csv"
    )


# =====================================
# 3. STORE AND PRODUCT BREAKDOWN API
# =====================================

@app.route("/api/breakdown")
def breakdown():

    days = int(request.args.get("days", 30))

    if days not in [7, 30, 90]:
        return jsonify({"error": "Invalid forecast period"}), 400

    selected_dates = sorted(forecast_data["date"].unique())[:days]

    data = forecast_data[
        forecast_data["date"].isin(selected_dates)
    ].copy()

    store = request.args.get("store", "all")
    item = request.args.get("item", "all")

    if store != "all":
        data = data[data["store"] == int(store)]

    if item != "all":
        data = data[data["item"] == int(item)]

    store_data = (
        data.groupby("store")["predicted_sales"]
        .sum()
        .sort_index()
    )

    product_data = (
        data.groupby("item")["predicted_sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    return jsonify({

        "stores": store_data.index.astype(int).tolist(),

        "store_sales": store_data.round(2).tolist(),

        "products": product_data.index.astype(int).tolist(),

        "product_sales": product_data.round(2).tolist()

    })


# =====================================
# 4. FORECAST SUMMARY API
# =====================================

@app.route("/api/forecast-summary")
def forecast_summary():

    days = int(request.args.get("days", 30))

    if days not in [7, 30, 90]:
        return jsonify({"error": "Invalid forecast period"}), 400

    selected_dates = sorted(forecast_data["date"].unique())[:days]

    data = forecast_data[
        forecast_data["date"].isin(selected_dates)
    ].copy()

    store = request.args.get("store", "all")
    item = request.args.get("item", "all")

    if store != "all":
        data = data[data["store"] == int(store)]

    if item != "all":
        data = data[data["item"] == int(item)]

    if data.empty:

        total_sales = 0.0
        highest_store = None
        highest_product = None

    else:

        total_sales = float(data["predicted_sales"].sum())

        highest_store = int(
            data.groupby("store")["predicted_sales"].sum().idxmax()
        )

        highest_product = int(
            data.groupby("item")["predicted_sales"].sum().idxmax()
        )

    return jsonify({

        "total_sales": round(total_sales, 2),

        "highest_store": highest_store,

        "highest_product": highest_product,

        "days": days

    })


# =====================================
# 5. ACTUAL VS FORECAST COMPARISON API
# =====================================

@app.route("/api/actual-vs-forecast")
def actual_vs_forecast():

    # Copy datasets
    actual = actual_data.copy()
    forecast = forecast_data.copy()

    # Apply store filter
    store = request.args.get("store", "all")

    if store != "all":

        actual = actual[actual["store"] == int(store)]

        forecast = forecast[forecast["store"] == int(store)]

    # Apply product filter
    item = request.args.get("item", "all")

    if item != "all":

        actual = actual[actual["item"] == int(item)]

        forecast = forecast[forecast["item"] == int(item)]

    # Historical actual sales: January to March 2017
    actual = actual[
        (actual["date"].dt.year == 2017) &
        (actual["date"].dt.month.isin([1, 2, 3]))
    ]

    # Forecast sales: January to March 2018
    forecast = forecast[
        (forecast["date"].dt.year == 2018) &
        (forecast["date"].dt.month.isin([1, 2, 3]))
    ]

    # Monthly actual sales
    actual_monthly = (
        actual.groupby(actual["date"].dt.month)["sales"]
        .sum()
        .reindex([1, 2, 3], fill_value=0)
    )

    # Monthly predicted sales
    forecast_monthly = (
        forecast.groupby(forecast["date"].dt.month)["predicted_sales"]
        .sum()
        .reindex([1, 2, 3], fill_value=0)
    )

    return jsonify({

        "labels": ["January", "February", "March"],

        "actual_sales": actual_monthly.round(2).tolist(),

        "forecast_sales": forecast_monthly.round(2).tolist()

    })


# =====================================
# 6. FORECAST INSIGHTS API
# =====================================

@app.route("/api/forecast-insights")
def forecast_insights():

    days = int(request.args.get("days", 90))

    if days not in [7, 30, 90]:
        return jsonify({"error": "Invalid forecast period"}), 400

    # Apply filters
    store = request.args.get("store", "all")
    item = request.args.get("item", "all")

    # Filter forecast data
    forecast = forecast_data.copy()

    if store != "all":
        forecast = forecast[forecast["store"] == int(store)]

    if item != "all":
        forecast = forecast[forecast["item"] == int(item)]

    # Select requested forecast dates
    selected_dates = sorted(forecast_data["date"].unique())[:days]

    forecast = forecast[
        forecast["date"].isin(selected_dates)
    ].copy()

    if forecast.empty:

        return jsonify({
            "highest_month": "No data",
            "highest_store": "No data",
            "highest_product": "No data",
            "sales_change": None
        })

    # Highest forecast month
    monthly_sales = (
        forecast.groupby(forecast["date"].dt.month)["predicted_sales"]
        .sum()
    )

    highest_month_number = int(monthly_sales.idxmax())

    highest_month = pd.Timestamp(
        year=2018,
        month=highest_month_number,
        day=1
    ).strftime("%B")

    # Highest sales store
    highest_store = int(
        forecast.groupby("store")["predicted_sales"]
        .sum().idxmax()
    )

    # Highest demand product
    highest_product = int(
        forecast.groupby("item")["predicted_sales"]
        .sum().idxmax()
    )

    # Compare January-March 2017 actual sales
    # with January-March 2018 forecast sales

    actual = actual_data.copy()
    comparison_forecast = forecast_data.copy()

    if store != "all":
        actual = actual[actual["store"] == int(store)]
        comparison_forecast = comparison_forecast[
            comparison_forecast["store"] == int(store)
        ]

    if item != "all":
        actual = actual[actual["item"] == int(item)]
        comparison_forecast = comparison_forecast[
            comparison_forecast["item"] == int(item)
        ]

    actual = actual[
        (actual["date"].dt.year == 2017) &
        (actual["date"].dt.month.isin([1, 2, 3]))
    ]

    comparison_forecast = comparison_forecast[
        (comparison_forecast["date"].dt.year == 2018) &
        (comparison_forecast["date"].dt.month.isin([1, 2, 3]))
    ]

    actual_total = actual["sales"].sum()

    forecast_total = comparison_forecast["predicted_sales"].sum()

    if actual_total > 0:

        sales_change = round(
            ((forecast_total - actual_total) / actual_total) * 100,
            2
        )

    else:
        sales_change = None

    return jsonify({

        "highest_month": highest_month,

        "highest_store": highest_store,

        "highest_product": highest_product,

        "sales_change": sales_change

    })



# =====================================
# RUN FLASK APPLICATION
# =====================================

if __name__ == "__main__":

    app.run(debug=True)
