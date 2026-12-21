
import pandas as pd
import matplotlib.pyplot as plt
import os

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Clean and prepare data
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

# Convert month to readable string
monthly_sales["Month"] = monthly_sales["Month"].astype(str)

# Create numerical time feature
monthly_sales["Month_Index"] = range(len(monthly_sales))

print("\nHistorical Monthly Sales:")
print(monthly_sales[["Month", "Total_Revenue"]].to_string(index=False))

print("\nTotal Historical Months:", len(monthly_sales))

# Prepare features and target
X = monthly_sales[["Month_Index"]]
y = monthly_sales["Total_Revenue"]

# Use the last 3 months for testing
if len(monthly_sales) < 6:
    raise ValueError("Not enough monthly data for forecasting.")

X_train = X.iloc[:-3]
X_test = X.iloc[-3:]

y_train = y.iloc[:-3]
y_test = y.iloc[-3:]

# Train evaluation model
evaluation_model = LinearRegression()
evaluation_model.fit(X_train, y_train)

# Predict test period
test_predictions = evaluation_model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, test_predictions)
rmse = np.sqrt(mean_squared_error(y_test, test_predictions))

print("\nModel Evaluation:")
print("Mean Absolute Error (MAE): £", round(mae, 2))
print("Root Mean Squared Error (RMSE): £", round(rmse, 2))

# Save actual vs predicted test results
evaluation_results = pd.DataFrame({
    "Month": monthly_sales["Month"].iloc[-3:].values,
    "Actual_Revenue": y_test.values,
    "Predicted_Revenue": test_predictions
})

evaluation_results["Prediction_Error"] = (
    evaluation_results["Actual_Revenue"] -
    evaluation_results["Predicted_Revenue"]
)

evaluation_results.to_csv(
    "reports/sales_forecast_model_evaluation.csv",
    index=False
)

# Train final model using all historical data
final_model = LinearRegression()
final_model.fit(X, y)

# Predict next 3 months
future_indices = pd.DataFrame({
    "Month_Index": range(
        len(monthly_sales),
        len(monthly_sales) + 3
    )
})

future_predictions = final_model.predict(future_indices)

# Create future month names
last_month = pd.Period(monthly_sales["Month"].iloc[-1], freq="M")

future_months = [
    str(last_month + i) for i in range(1, 4)
]

forecast_df = pd.DataFrame({
    "Month": future_months,
    "Predicted_Revenue": future_predictions
})

# Prevent negative revenue predictions
forecast_df["Predicted_Revenue"] = (
    forecast_df["Predicted_Revenue"].clip(lower=0)
)

print("\nNext 3 Months Sales Forecast:")
print(forecast_df.to_string(index=False))

# Save forecast report
forecast_df.to_csv(
    "reports/next_3_months_sales_forecast.csv",
    index=False
)

# Save historical monthly revenue
monthly_sales.to_csv(
    "reports/historical_monthly_revenue.csv",
    index=False
)

# Chart 1: Historical revenue and future forecast
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Total_Revenue"],
    marker="o",
    label="Historical Revenue"
)

plt.plot(
    forecast_df["Month"],
    forecast_df["Predicted_Revenue"],
    marker="o",
    linestyle="--",
    label="Forecast Revenue"
)

plt.title("Historical Sales and Future Revenue Forecast")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/sales_forecast_trend.png")
plt.close()

# Chart 2: Actual vs predicted test results
plt.figure(figsize=(10, 6))

plt.plot(
    evaluation_results["Month"],
    evaluation_results["Actual_Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    evaluation_results["Month"],
    evaluation_results["Predicted_Revenue"],
    marker="o",
    linestyle="--",
    label="Predicted Revenue"
)

plt.title("Actual vs Predicted Sales - Test Period")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/actual_vs_predicted_sales.png")
plt.close()

print("\nSales forecast chart created successfully!")
print("Actual vs predicted chart created successfully!")
print("\nAll sales forecasting reports saved successfully!")
