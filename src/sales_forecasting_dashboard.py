
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load the previous Day 64 reports
historical = pd.read_csv(
    "reports/advanced_monthly_sales_analysis.csv"
)

forecast = pd.read_csv(
    "reports/advanced_sales_forecast.csv"
)

evaluation = pd.read_csv(
    "reports/moving_average_model_evaluation.csv"
)

print("Forecasting Reports Loaded Successfully!")

# Prepare data
historical["Month"] = pd.to_datetime(historical["Month"])
forecast["Month"] = pd.to_datetime(forecast["Month"])

historical = historical.sort_values("Month")
forecast = forecast.sort_values("Month")

# Display historical sales summary
total_revenue = historical["Total_Revenue"].sum()
average_revenue = historical["Total_Revenue"].mean()

highest_month = historical.loc[
    historical["Total_Revenue"].idxmax()
]

lowest_month = historical.loc[
    historical["Total_Revenue"].idxmin()
]

print("\nSales Forecasting Dashboard Summary")
print("-----------------------------------")
print("Total Historical Revenue: £", round(total_revenue, 2))
print("Average Monthly Revenue: £", round(average_revenue, 2))
print(
    "Highest Revenue Month:",
    highest_month["Month"].strftime("%Y-%m")
)
print("Highest Revenue: £", round(highest_month["Total_Revenue"], 2))
print(
    "Lowest Revenue Month:",
    lowest_month["Month"].strftime("%Y-%m")
)
print("Lowest Revenue: £", round(lowest_month["Total_Revenue"], 2))

# Display forecast
print("\nNext 3 Months Forecast:")
print(
    forecast.assign(
        Month=forecast["Month"].dt.strftime("%Y-%m")
    ).to_string(index=False)
)

print("\nModel Evaluation:")
print(evaluation.to_string(index=False))

# Save dashboard summary
summary = pd.DataFrame({
    "Metric": [
        "Total Historical Revenue",
        "Average Monthly Revenue",
        "Highest Revenue",
        "Lowest Revenue",
        "MAE",
        "RMSE"
    ],
    "Value": [
        total_revenue,
        average_revenue,
        highest_month["Total_Revenue"],
        lowest_month["Total_Revenue"],
        evaluation.loc[evaluation["Metric"] == "MAE", "Value"].iloc[0],
        evaluation.loc[evaluation["Metric"] == "RMSE", "Value"].iloc[0]
    ]
})

summary.to_csv(
    "reports/sales_forecasting_dashboard_summary.csv",
    index=False
)

# Create combined dashboard
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Chart 1: Historical monthly revenue
axes[0, 0].plot(
    historical["Month"],
    historical["Total_Revenue"],
    marker="o"
)
axes[0, 0].set_title("Historical Monthly Revenue")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (£)")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True)

# Chart 2: Actual vs moving average
axes[0, 1].plot(
    historical["Month"],
    historical["Total_Revenue"],
    marker="o",
    label="Actual Revenue"
)
axes[0, 1].plot(
    historical["Month"],
    historical["Moving_Average_3M"],
    marker="s",
    label="3-Month Moving Average"
)
axes[0, 1].set_title("Actual vs Moving Average")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Revenue (£)")
axes[0, 1].tick_params(axis="x", rotation=45)
axes[0, 1].legend()
axes[0, 1].grid(True)

# Chart 3: Next 3 months forecast
axes[1, 0].plot(
    forecast["Month"],
    forecast["Predicted_Revenue"],
    marker="o"
)
axes[1, 0].set_title("Next 3 Months Sales Forecast")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Predicted Revenue (£)")
axes[1, 0].tick_params(axis="x", rotation=45)
axes[1, 0].grid(True)

# Chart 4: Historical and forecast comparison
axes[1, 1].plot(
    historical["Month"],
    historical["Total_Revenue"],
    marker="o",
    label="Historical Revenue"
)
axes[1, 1].plot(
    forecast["Month"],
    forecast["Predicted_Revenue"],
    marker="s",
    linestyle="--",
    label="Forecast Revenue"
)
axes[1, 1].set_title("Historical vs Future Forecast")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Revenue (£)")
axes[1, 1].tick_params(axis="x", rotation=45)
axes[1, 1].legend()
axes[1, 1].grid(True)

plt.suptitle(
    "DataPulse - Sales Forecasting Dashboard",
    fontsize=16
)

plt.tight_layout()

plt.savefig(
    "reports/sales_forecasting_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nSales forecasting dashboard created successfully!")

print("\nAll Day 65 reports saved successfully!")
