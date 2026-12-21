
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------
# DAY 70: DATAPULSE FINAL DASHBOARD
# -----------------------------------------

os.makedirs("reports", exist_ok=True)

# Load original dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("DataPulse Dataset Loaded Successfully!")

# -----------------------------------------
# TASK 1: DATA CLEANING AND KPI ANALYSIS
# -----------------------------------------

df = df.dropna(subset=["InvoiceNo", "InvoiceDate", "StockCode", "Country"])

df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Keep only valid sales
sales = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

sales["Revenue"] = sales["Quantity"] * sales["UnitPrice"]

total_revenue = sales["Revenue"].sum()
total_transactions = sales["InvoiceNo"].nunique()
total_products = sales["StockCode"].nunique()
total_countries = sales["Country"].nunique()
total_customers = sales["CustomerID"].nunique()

average_order_value = total_revenue / total_transactions

print("\nDATAPULSE FINAL BUSINESS KPIs")
print("-----------------------------")
print("Total Revenue: £", round(total_revenue, 2))
print("Total Transactions:", total_transactions)
print("Total Customers:", total_customers)
print("Total Products:", total_products)
print("Total Countries:", total_countries)
print("Average Order Value: £", round(average_order_value, 2))

# Save KPI summary
kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Transactions",
        "Total Customers",
        "Total Products",
        "Total Countries",
        "Average Order Value"
    ],
    "Value": [
        round(total_revenue, 2),
        total_transactions,
        total_customers,
        total_products,
        total_countries,
        round(average_order_value, 2)
    ]
})

kpi_summary.to_csv(
    "reports/datapulse_final_kpi_summary.csv",
    index=False
)

# -----------------------------------------
# TASK 2: SALES PERFORMANCE ANALYSIS
# -----------------------------------------

monthly_sales = sales.copy()

monthly_sales["Month"] = (
    monthly_sales["InvoiceDate"].dt.to_period("M").astype(str)
)

monthly_revenue = monthly_sales.groupby(
    "Month"
)["Revenue"].sum().reset_index()

country_revenue = sales.groupby(
    "Country"
)["Revenue"].sum().sort_values(
    ascending=False
).head(10).reset_index()

# -----------------------------------------
# TASK 3: CUSTOMER INSIGHTS
# -----------------------------------------

rfm = pd.read_csv(
    "reports/customer_rfm_segment_summary.csv"
)

clv = pd.read_csv(
    "reports/customer_clv_segment_summary.csv"
)

print("\nRFM CUSTOMER SEGMENTS")
print("---------------------")
print(rfm.to_string(index=False))

print("\nCLV CUSTOMER SEGMENTS")
print("---------------------")
print(clv.to_string(index=False))

# -----------------------------------------
# TASK 4: PRODUCT PERFORMANCE
# -----------------------------------------

product_revenue = sales.groupby(
    "StockCode"
)["Revenue"].sum().sort_values(
    ascending=False
).head(10).reset_index()

print("\nTOP 10 PRODUCTS BY REVENUE")
print("--------------------------")
print(product_revenue.to_string(index=False))

# -----------------------------------------
# CREATE FINAL DASHBOARD
# -----------------------------------------

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

fig.suptitle(
    "DATAPULSE - FINAL DATA ANALYTICS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

# Chart 1: Monthly sales trend
axes[0, 0].plot(
    monthly_revenue["Month"],
    monthly_revenue["Revenue"],
    marker="o"
)

axes[0, 0].set_title("Monthly Revenue Trend")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Revenue (£)")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True)

# Chart 2: Top 10 countries
axes[0, 1].barh(
    country_revenue["Country"],
    country_revenue["Revenue"]
)

axes[0, 1].set_title("Top 10 Countries by Revenue")
axes[0, 1].set_xlabel("Revenue (£)")
axes[0, 1].invert_yaxis()

# Chart 3: RFM revenue contribution
axes[1, 0].pie(
    rfm["Total_Monetary"],
    labels=rfm["Customer_Segment"],
    autopct="%1.1f%%",
    startangle=90
)

axes[1, 0].set_title("Customer Revenue by RFM Segment")

# Chart 4: CLV customer distribution
axes[1, 1].bar(
    clv["CLV_Segment"].astype(str),
    clv["Customer_Count"]
)

axes[1, 1].set_title("Customer Distribution by CLV")
axes[1, 1].set_xlabel("CLV Segment")
axes[1, 1].set_ylabel("Number of Customers")

plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig(
    "reports/datapulse_final_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nFinal DataPulse dashboard created successfully!")

# -----------------------------------------
# CREATE PROJECT DOCUMENTATION
# -----------------------------------------

readme_content = f"""
# DataPulse - 70-Day Data Analytics Project

## Project Overview
DataPulse is an end-to-end data analytics project
using an Online Retail dataset.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Data Cleaning
- Exploratory Data Analysis
- Customer Segmentation
- RFM Analysis
- Customer Lifetime Value Analysis
- Sales Forecasting
- Data Visualization

## Final Business KPIs

- Total Revenue: £{total_revenue:,.2f}
- Total Transactions: {total_transactions:,}
- Total Customers: {total_customers:,}
- Total Products: {total_products:,}
- Total Countries: {total_countries:,}
- Average Order Value: £{average_order_value:,.2f}

## Major Project Areas

1. Sales and Revenue Analysis
2. Product Performance Analysis
3. Customer Behaviour Analysis
4. Customer Retention Analysis
5. RFM Customer Segmentation
6. Marketing Strategy Analysis
7. Customer Lifetime Value Analysis
8. Sales Forecasting
9. Business Dashboard Development

## Final Output Files

- reports/datapulse_final_kpi_summary.csv
- reports/datapulse_final_dashboard.png

## Conclusion

DataPulse demonstrates practical data analytics
skills through data preparation, business analysis,
customer insights, forecasting and visualization.
"""

with open(
    "reports/DATAPULSE_PROJECT_SUMMARY.md",
    "w",
    encoding="utf-8"
) as file:
    file.write(readme_content)

print("DataPulse project documentation created successfully!")

print("\n======================================")
print("DATAPULSE 70-DAY PROJECT FINAL OUTPUT")
print("======================================")
print("KPI summary saved successfully!")
print("Dashboard saved successfully!")
print("Project summary saved successfully!")
print("\nDay 70 final dashboard completed successfully!")
