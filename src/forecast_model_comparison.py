
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Clean dataset
df = df.dropna(subset=["InvoiceDate"]).copy()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Keep valid sales transactions
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
sales_df["Revenue"] = (
    sales_df["Quantity"] * sales_df["UnitPrice"]
)

# Extract month
sales_df["Month"] = (
    sales_df["InvoiceDate"].dt.to_period("M")
)

# Calculate monthly revenue
monthly_sales = sales_df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum")
).reset_index()

monthly_sales = monthly_sales.sort_values("Month").reset_index(drop=True)

# Create numerical month index
monthly_sales["Month_Index"] = range(len(monthly_sales))

print("\nHistorical Monthly Sales:")
print(monthly_sales.to_string(index=False))

# Prepare features and target
X = monthly_sales[["Month_Index"]]
y = monthly_sales["Total_Revenue"]

# Use chronological split: first 10 months for training,
# last 3 months for testing
X_train = X.iloc[:-3]
X_test = X.iloc[-3:]

y_train = y.iloc[:-3]
y_test = y.iloc[-3:]

# Define models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(
        max_depth=3,
        random_state=42
    ),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=3,
        random_state=42
    )
}

# Store evaluation results
results = []
predictions = {}

# Train and evaluate models
for model_name, model in models.items():

    model.fit(X_train, y_train)

    predicted_values = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predicted_values
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predicted_values
        )
    )

    predictions[model_name] = predicted_values

    results.append({
        "Model": model_name,
        "MAE": mae,
        "RMSE": rmse
    })

    print("\nModel:", model_name)
    print("MAE: £", round(mae, 2))
    print("RMSE: £", round(rmse, 2))

# Create comparison dataframe
comparison_df = pd.DataFrame(results)

comparison_df = comparison_df.sort_values(
    "MAE"
).reset_index(drop=True)

print("\nModel Performance Comparison:")
print(comparison_df.to_string(index=False))

# Identify best model
best_model_name = comparison_df.iloc[0]["Model"]

print("\nBest Performing Model:")
print(best_model_name)

# Save comparison report
comparison_df.to_csv(
    "reports/forecast_model_comparison.csv",
    index=False
)

# Save actual vs predicted results
prediction_df = pd.DataFrame({
    "Month": monthly_sales["Month"].astype(str).iloc[-3:].values,
    "Actual_Revenue": y_test.values
})

for model_name, predicted_values in predictions.items():
    prediction_df[
        model_name.replace(" ", "_") + "_Prediction"
    ] = predicted_values

prediction_df.to_csv(
    "reports/forecast_model_predictions.csv",
    index=False
)

# Chart 1: Compare MAE
plt.figure(figsize=(10, 6))

plt.bar(
    comparison_df["Model"],
    comparison_df["MAE"]
)

plt.title("Forecasting Model Comparison - MAE")
plt.xlabel("Model")
plt.ylabel("Mean Absolute Error (£)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("reports/forecast_model_mae_comparison.png")
plt.close()

# Chart 2: Compare RMSE
plt.figure(figsize=(10, 6))

plt.bar(
    comparison_df["Model"],
    comparison_df["RMSE"]
)

plt.title("Forecasting Model Comparison - RMSE")
plt.xlabel("Model")
plt.ylabel("Root Mean Squared Error (£)")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("reports/forecast_model_rmse_comparison.png")
plt.close()

# Chart 3: Actual vs predicted revenue
plt.figure(figsize=(12, 6))

plt.plot(
    prediction_df["Month"],
    prediction_df["Actual_Revenue"],
    marker="o",
    linewidth=2,
    label="Actual Revenue"
)

for model_name in predictions:
    column_name = model_name.replace(" ", "_") + "_Prediction"

    plt.plot(
        prediction_df["Month"],
        prediction_df[column_name],
        marker="o",
        linestyle="--",
        label=model_name
    )

plt.title("Actual vs Predicted Revenue - Model Comparison")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/forecast_model_prediction_comparison.png")
plt.close()

print("\nMAE comparison chart created successfully!")
print("RMSE comparison chart created successfully!")
print("Prediction comparison chart created successfully!")

print("\nAll forecasting model comparison reports saved successfully!")
