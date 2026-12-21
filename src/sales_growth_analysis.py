
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Remove missing dates
df = df.dropna(subset=["InvoiceDate"]).copy()

# Convert columns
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
    sales_df["InvoiceDate"].dt.to_period("M").astype(str)
)

print("\nSales Growth Analysis")
print("---------------------")
print("Total Sales Transactions:", len(sales_df))
print("Total Months:", sales_df["Month"].nunique())

# Calculate monthly sales performance
monthly_sales = sales_df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Transactions=("InvoiceNo", "nunique")
).reset_index()

# Calculate month-over-month revenue growth
monthly_sales["Previous_Month_Revenue"] = (
    monthly_sales["Total_Revenue"].shift(1)
)

monthly_sales["MoM_Growth_Percentage"] = (
    (
        monthly_sales["Total_Revenue"] -
        monthly_sales["Previous_Month_Revenue"]
    ) /
    monthly_sales["Previous_Month_Revenue"]
) * 100

# First month has no previous month
monthly_sales["MoM_Growth_Percentage"] = (
    monthly_sales["MoM_Growth_Percentage"].round(2)
)

print("\nMonthly Sales Performance:")
print(monthly_sales.to_string(index=False))

# Identify highest and lowest revenue months
highest_month = monthly_sales.loc[
    monthly_sales["Total_Revenue"].idxmax()
]

lowest_month = monthly_sales.loc[
    monthly_sales["Total_Revenue"].idxmin()
]

print("\nHighest Revenue Month:")
print(highest_month["Month"])
print("Revenue: £", round(highest_month["Total_Revenue"], 2))

print("\nLowest Revenue Month:")
print(lowest_month["Month"])
print("Revenue: £", round(lowest_month["Total_Revenue"], 2))

# Identify highest growth month
growth_data = monthly_sales.dropna(
    subset=["MoM_Growth_Percentage"]
)

highest_growth_month = growth_data.loc[
    growth_data["MoM_Growth_Percentage"].idxmax()
]

lowest_growth_month = growth_data.loc[
    growth_data["MoM_Growth_Percentage"].idxmin()
]

print("\nHighest Month-over-Month Growth:")
print(highest_growth_month["Month"])
print("Growth:", highest_growth_month["MoM_Growth_Percentage"], "%")

print("\nLowest Month-over-Month Growth:")
print(lowest_growth_month["Month"])
print("Growth:", lowest_growth_month["MoM_Growth_Percentage"], "%")

# Save monthly sales report
monthly_sales.to_csv(
    "reports/monthly_sales_growth_analysis.csv",
    index=False
)

# Save highest and lowest month summary
summary = pd.DataFrame([
    {
        "Metric": "Highest Revenue Month",
        "Month": highest_month["Month"],
        "Value": highest_month["Total_Revenue"]
    },
    {
        "Metric": "Lowest Revenue Month",
        "Month": lowest_month["Month"],
        "Value": lowest_month["Total_Revenue"]
    },
    {
        "Metric": "Highest MoM Growth Month",
        "Month": highest_growth_month["Month"],
        "Value": highest_growth_month["MoM_Growth_Percentage"]
    },
    {
        "Metric": "Lowest MoM Growth Month",
        "Month": lowest_growth_month["Month"],
        "Value": lowest_growth_month["MoM_Growth_Percentage"]
    }
])

summary.to_csv(
    "reports/sales_growth_summary.csv",
    index=False
)

# Chart 1: Monthly revenue trend
plt.figure(figsize=(12, 6))
plt.plot(
    monthly_sales["Month"],
    monthly_sales["Total_Revenue"],
    marker="o"
)
plt.title("Monthly Revenue Growth Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("reports/monthly_revenue_growth_trend.png")
plt.close()

# Chart 2: Month-over-month growth
plt.figure(figsize=(12, 6))
plt.bar(
    monthly_sales["Month"],
    monthly_sales["MoM_Growth_Percentage"]
)
plt.axhline(y=0, linewidth=1)
plt.title("Month-over-Month Revenue Growth")
plt.xlabel("Month")
plt.ylabel("Growth (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_revenue_growth_percentage.png")
plt.close()

print("\nMonthly revenue trend chart created successfully!")
print("Month-over-month growth chart created successfully!")
print("\nAll sales growth reports saved successfully!")
