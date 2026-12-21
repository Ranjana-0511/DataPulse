
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract Month
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# =================================
# 1. MONTHLY SALES CHART
# =================================

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/monthly_sales_chart.png")
plt.show()

print("Monthly Sales Chart Saved Successfully!")

# =================================
# 2. TOP 10 PRODUCTS CHART
# =================================

product_sales = df.groupby("Description")["Revenue"].sum()

top_products = product_sales.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_products.plot(kind="bar", color="green")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product Name")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("reports/top_10_products_chart.png")
plt.show()

print("Top 10 Products Chart Saved Successfully!")

# =================================
# 3. TOP 10 COUNTRIES CHART
# =================================

country_sales = df.groupby("Country")["Revenue"].sum()

top_countries = country_sales.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_countries.plot(kind="bar", color="orange")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/top_10_countries_chart.png")
plt.show()

print("Top 10 Countries Chart Saved Successfully!")

print("\nAll Sales Visualizations Completed Successfully!")
