import pandas as pd
import numpy as np

# Load improved dataset
file_path = "data/processed/online_retail_improved.csv"

df = pd.read_csv(file_path)

# Convert InvoiceDate into datetime format
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

print("DATASET LOADED SUCCESSFULLY!")
print("Dataset Shape:", df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())
# Calculate Sales Revenue
print("\n===== SALES REVENUE ANALYSIS =====")

df['Revenue'] = df['Quantity'] * df['UnitPrice']

total_revenue = df['Revenue'].sum()

print("Total Revenue:", round(total_revenue, 2))
print("Total Transactions:", len(df))
print("Average Transaction Revenue:",
      round(df['Revenue'].mean(), 2))
# Top 10 Best-Selling Products
print("\n===== TOP 10 BEST-SELLING PRODUCTS =====")

product_sales = (
    df[df['Quantity'] > 0]
    .groupby('Description')['Quantity']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(product_sales)
# Customer Purchasing Analysis
print("\n===== TOP 10 CUSTOMERS =====")

customer_sales = (
    df[df['CustomerID'].notnull() & (df['Quantity'] > 0)]
    .groupby('CustomerID')['Revenue']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(customer_sales)
# Country-wise Sales Analysis
print("\n===== COUNTRY-WISE SALES =====")

country_sales = (
    df[df['Quantity'] > 0]
    .groupby('Country')['Revenue']
    .sum()
    .sort_values(ascending=False)
)

print(country_sales.head(10))
import matplotlib.pyplot as plt

# Top 10 Products Visualization
print("\n===== TOP 10 PRODUCTS GRAPH =====")

plt.figure(figsize=(12, 6))

product_sales.sort_values().plot(
    kind='barh',
    color='skyblue'
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("reports/top_10_products.png")

plt.show()

print("Product Graph Saved Successfully!")
# Country-wise Sales Visualization

plt.figure(figsize=(12, 6))

country_sales.head(10).sort_values().plot(
    kind='barh',
    color='lightgreen'
)

plt.title("Top 10 Countries by Sales Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig("reports/country_sales.png")
plt.show()

print("Country Sales Graph Saved Successfully!")
# Generate EDA Summary Report

eda_report = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Transactions",
        "Average Transaction Revenue",
        "Top Selling Product",
        "Top Revenue Country"
    ],
    "Value": [
        round(total_revenue, 2),
        len(df),
        round(df['Revenue'].mean(), 2),
        product_sales.index[0],
        country_sales.index[0]
    ]
})

eda_report.to_csv(
    "reports/eda_summary_report.csv",
    index=False
)

print("\nEDA SUMMARY REPORT SAVED SUCCESSFULLY!")
print(eda_report)