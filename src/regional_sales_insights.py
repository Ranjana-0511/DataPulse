
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# Remove missing country values
df = df.dropna(subset=["Country"]).copy()

# Convert InvoiceNo to string
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Keep valid sales transactions
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

# Map countries into geographical regions
region_mapping = {
    "United Kingdom": "Europe",
    "Germany": "Europe",
    "France": "Europe",
    "EIRE": "Europe",
    "Netherlands": "Europe",
    "Belgium": "Europe",
    "Spain": "Europe",
    "Portugal": "Europe",
    "Italy": "Europe",
    "Switzerland": "Europe",
    "Austria": "Europe",
    "Norway": "Europe",
    "Sweden": "Europe",
    "Denmark": "Europe",
    "Finland": "Europe",
    "Poland": "Europe",
    "Greece": "Europe",
    "Iceland": "Europe",
    "Channel Islands": "Europe",
    "European Community": "Europe",
    "Lithuania": "Europe",
    "Malta": "Europe",
    "Czech Republic": "Europe",
    "Cyprus": "Middle East",
    "Israel": "Middle East",
    "Lebanon": "Middle East",
    "Bahrain": "Middle East",
    "United Arab Emirates": "Middle East",
    "Saudi Arabia": "Middle East",
    "Japan": "Asia",
    "Singapore": "Asia",
    "Australia": "Oceania",
    "USA": "North America",
    "Brazil": "South America",
    "RSA": "Africa"
}

# Assign regions
sales_df["Region"] = sales_df["Country"].map(region_mapping)
sales_df["Region"] = sales_df["Region"].fillna("Other / Unclassified")

# Display basic information
print("\nRegional Sales Analysis")
print("-----------------------")
print("Total Sales Transactions:", len(sales_df))
print("Total Countries:", sales_df["Country"].nunique())
print("Total Regions:", sales_df["Region"].nunique())

# Group sales by region
regional_sales = sales_df.groupby("Region").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Transactions=("InvoiceNo", "nunique"),
    Total_Countries=("Country", "nunique")
).reset_index()

# Calculate revenue contribution
total_revenue = regional_sales["Total_Revenue"].sum()

regional_sales["Revenue_Contribution_Percentage"] = (
    regional_sales["Total_Revenue"] / total_revenue
) * 100

# Sort by revenue
regional_sales = regional_sales.sort_values(
    "Total_Revenue", ascending=False
).reset_index(drop=True)

print("\nRegional Sales Performance:")
print(regional_sales.to_string(index=False))

# Identify highest and lowest revenue regions
print("\nHighest Revenue Region:")
print(regional_sales.iloc[0]["Region"])

print("\nLowest Revenue Region:")
print(regional_sales.iloc[-1]["Region"])

# Country-wise sales within each region
country_region_sales = sales_df.groupby(
    ["Region", "Country"]
).agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Transactions=("InvoiceNo", "nunique")
).reset_index()

country_region_sales = country_region_sales.sort_values(
    ["Region", "Total_Revenue"],
    ascending=[True, False]
)

# Save CSV reports
regional_sales.to_csv(
    "reports/regional_sales_insights.csv", index=False
)

country_region_sales.to_csv(
    "reports/country_sales_by_region.csv", index=False
)

# Chart 1: Regional revenue
plt.figure(figsize=(10, 6))
plt.bar(
    regional_sales["Region"],
    regional_sales["Total_Revenue"]
)
plt.title("Regional Revenue Performance")
plt.xlabel("Region")
plt.ylabel("Total Revenue (£)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/regional_revenue_performance.png")
plt.close()

# Chart 2: Regional quantity
plt.figure(figsize=(10, 6))
plt.bar(
    regional_sales["Region"],
    regional_sales["Total_Quantity"]
)
plt.title("Regional Quantity Sold")
plt.xlabel("Region")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/regional_quantity_performance.png")
plt.close()

print("\nRegional revenue chart created successfully!")
print("Regional quantity chart created successfully!")
print("\nAll regional sales reports saved successfully!")
