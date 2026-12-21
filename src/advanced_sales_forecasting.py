
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Prepare data
df = df.dropna(subset=["InvoiceDate"]).copy()
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Remove cancelled invoices and invalid sales
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

# Extract month
sales_df["Month"] = sales_df["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = sales_df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum")
).reset_index()

monthly_sales = monthly_sales.sort_values("Month").reset_index(drop=True)

print("\nHistorical Monthly Revenue:")
print(monthly_sales.to_string(index=False))

# Calculate 3-month moving average
monthly_sales["Moving_Average_3M"] = (
    monthly_sales["Total_Revenue"].shift(1).rolling(window=3).mean()
)

# Calculate prediction errors
monthly_sales["Forecast_Error"] = (
    monthly_sales["Total_Revenue"] -
    monthly_sales["Moving_Average_3M"]
)

monthly_sales["Absolute_Error"] = monthly_sales["Forecast_Error"].abs()

print("\n3-Month Moving Average Analysis:")
print(monthly_sales.to_string(index=False))

# Evaluate forecast accuracy
evaluation_df = monthly_sales.dropna(
    subset=["Moving_Average_3M"]
).copy()

mae = evaluation_df["Absolute_Error"].mean()

rmse = np.sqrt(
    (evaluation_df["Forecast_Error"] ** 2).mean()
)

print("\nMoving Average Model Evaluation:")
print("MAE: £", round(mae, 2))
print("RMSE: £", round(rmse, 2))

# Forecast next 3 months recursively
recent_values = monthly_sales["Total_Revenue"].tail(3).tolist()

last_month = monthly_sales["Month"].iloc[-1]

forecast_results = []

for i in range(1, 4):
    predicted_revenue = np.mean(recent_values[-3:])

    forecast_month = last_month + i

    forecast_results.append({
        "Month": str(forecast_month),
        "Predicted_Revenue": round(predicted_revenue, 2)
    })

    recent_values.append(predicted_revenue)

forecast_df = pd.DataFrame(forecast_results)

print("\nNext 3 Months Sales Forecast:")
print(forecast_df.to_string(index=False))

# Save CSV reports
monthly_sales["Month"] = monthly_sales["Month"].astype(str)

monthly_sales.to_csv(
    "reports/advanced_monthly_sales_analysis.csv",
    index=False
)

forecast_df.to_csv(
    "reports/advanced_sales_forecast.csv",
    index=False
)

evaluation_summary = pd.DataFrame({
    "Metric": ["MAE", "RMSE"],
    "Value": [round(mae, 2), round(rmse, 2)]
})

evaluation_summary.to_csv(
    "reports/moving_average_model_evaluation.csv",
    index=False
)

# Chart 1: Actual revenue and moving average
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Total_Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    monthly_sales["Month"],
    monthly_sales["Moving_Average_3M"],
    marker="s",
    label="3-Month Moving Average"
)

plt.title("Monthly Sales and 3-Month Moving Average")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/advanced_sales_moving_average.png")
plt.close()

print("\nMoving average chart created successfully!")

# Chart 2: Actual vs forecasted values
plt.figure(figsize=(12, 6))

plt.plot(
    evaluation_df["Month"].astype(str),
    evaluation_df["Total_Revenue"],
    marker="o",
    label="Actual Revenue"
)

plt.plot(
    evaluation_df["Month"].astype(str),
    evaluation_df["Moving_Average_3M"],
    marker="s",
    label="Moving Average Prediction"
)

plt.title("Actual vs Moving Average Predictions")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/advanced_forecast_accuracy.png")
plt.close()

print("Forecast accuracy chart created successfully!")

print("\nAll Day 64 forecasting reports saved successfully!")
