
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# 2. Data preparation
df = df.dropna(subset=["Country"]).copy()

df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Keep valid sales transactions only
sales_df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

print("\nTotal Sales Transactions:", len(sales_df))
print("Total Countries:", sales_df["Country"].nunique())

# 3. Country-wise sales analysis
country_sales = (
    sales_df.groupby("Country")
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Total_Transactions=("InvoiceNo", "nunique")
    )
    .reset_index()
    .sort_values(by="Total_Revenue", ascending=False)
)

top_10_countries = country_sales.head(10)
bottom_10_countries = country_sales.tail(10)

print("\nTop 10 Countries by Revenue:")
print(top_10_countries)

print("\nBottom 10 Countries by Revenue:")
print(bottom_10_countries)

# Calculate country revenue contribution
total_revenue = country_sales["Total_Revenue"].sum()

country_sales["Revenue_Contribution_Percentage"] = (
    country_sales["Total_Revenue"] / total_revenue
) * 100

# 4. Create top 10 countries chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10_countries["Country"],
    top_10_countries["Total_Revenue"]
)

plt.title("Top 10 Countries by Sales Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("reports/top_10_countries_by_revenue.png")
plt.show()

print("\nTop 10 countries chart created successfully!")

# Create bottom 10 countries chart
plt.figure(figsize=(12, 6))

plt.bar(
    bottom_10_countries["Country"],
    bottom_10_countries["Total_Revenue"]
)

plt.title("Bottom 10 Countries by Sales Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("reports/bottom_10_countries_by_revenue.png")
plt.show()

print("\nBottom 10 countries chart created successfully!")

# Save reports
country_sales.to_csv(
    "reports/country_sales_performance.csv",
    index=False
)

top_10_countries.to_csv(
    "reports/top_10_countries_by_revenue.csv",
    index=False
)

bottom_10_countries.to_csv(
    "reports/bottom_10_countries_by_revenue.csv",
    index=False
)

print("\nAll country sales reports saved successfully!")
