import pandas as pd
import numpy as np
import joblib
import os

from xgboost import XGBRegressor
from lightgbm import LGBMRegressor

from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Load processed dataset
df = pd.read_csv("dataset/processed/processed_data.csv")

df["date"] = pd.to_datetime(df["date"])

print("Dataset loaded:", df.shape)

# 2. Define input features
features = [
    "store",
    "item",
    "year",
    "month",
    "day",
    "day_of_week",
    "is_weekend",
    "week_of_year",
    "lag_1",
    "lag_7",
    "lag_14",
    "lag_28",
    "rolling_mean_7",
    "rolling_mean_28"
]

target = "sales"

# 3. Chronological train-validation split
train_data = df[df["date"] < "2017-01-01"]
valid_data = df[df["date"] >= "2017-01-01"]

X_train = train_data[features]
y_train = train_data[target]

X_valid = valid_data[features]
y_valid = valid_data[target]

print("\nTraining records:", len(X_train))
print("Validation records:", len(X_valid))

# 4. Define evaluation function
def evaluate_model(name, model, X_valid, y_valid):
    predictions = model.predict(X_valid)

    # Sales cannot be negative
    predictions = np.maximum(predictions, 0)

    mae = mean_absolute_error(y_valid, predictions)
    rmse = np.sqrt(mean_squared_error(y_valid, predictions))
    wape = (
        np.sum(np.abs(y_valid - predictions))
        / np.sum(np.abs(y_valid))
    ) * 100

    print(f"\n{name} Results")
    print("-------------------------")
    print("MAE:", round(mae, 3))
    print("RMSE:", round(rmse, 3))
    print("WAPE:", round(wape, 2), "%")

    return {
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "WAPE": wape
    }

# 5. Train XGBoost
print("\nTraining XGBoost...")

xgb_model = XGBRegressor(
    n_estimators=300,
    max_depth=8,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    objective="reg:squarederror",
    tree_method="hist",
    n_jobs=-1,
    random_state=42
)

xgb_model.fit(X_train, y_train)

# 6. Train LightGBM
print("\nTraining LightGBM...")

lgbm_model = LGBMRegressor(
    n_estimators=500,
    learning_rate=0.05,
    num_leaves=31,
    max_depth=-1,
    subsample=0.8,
    colsample_bytree=0.8,
    n_jobs=-1,
    random_state=42,
    verbosity=-1
)

lgbm_model.fit(X_train, y_train)

# 7. Evaluate both models
results = []

results.append(
    evaluate_model("XGBoost", xgb_model, X_valid, y_valid)
)

results.append(
    evaluate_model("LightGBM", lgbm_model, X_valid, y_valid)
)

# 8. Compare models
results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print(results_df.to_string(index=False))

# 9. Select model with lowest WAPE
best_name = results_df.loc[
    results_df["WAPE"].idxmin(), "Model"
]

best_model = (
    xgb_model if best_name == "XGBoost"
    else lgbm_model
)

# 10. Save best model
os.makedirs("models", exist_ok=True)

joblib.dump(best_model, "models/forecasting_model.pkl")

results_df.to_csv(
    "models/model_comparison.csv",
    index=False
)

print("\nBest Model:", best_name)
print("Model saved successfully!")
