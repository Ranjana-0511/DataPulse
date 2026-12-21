
import pandas as pd

# Load improved dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("===== BUSINESS INSIGHTS =====")

# Total Revenue
total_revenue = (df["Quantity"] * df["UnitPrice"]).sum()
print("\nTotal Revenue:", round(total_revenue, 2))

# Total Orders
total_orders = df["InvoiceNo"].nunique()
print("Total Orders:", total_orders)

# Total Customers
total_customers = df["CustomerID"].nunique()
print("Total Customers:", total_customers)

# Average Order Value
average_order_value = total_revenue / total_orders

print("Average Order Value:", round(average_order_value, 2))

# Top 10 Customers by Revenue

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

customer_sales = df.groupby("CustomerID")["Revenue"].sum()

top_customers = customer_sales.sort_values(
    ascending=False
).head(10)

print("\n===== TOP 10 CUSTOMERS =====")
print(top_customers)

# Save Top 10 Customers Report

top_customers.to_csv(
    "reports/top_10_customers.csv",
    header=["Total Revenue"]
)

print("\nTop 10 Customers Report Saved Successfully!")

# Top 10 Products by Revenue

product_sales = df.groupby("Description")["Revenue"].sum()

top_products = product_sales.sort_values(
    ascending=False
).head(10)

print("\n===== TOP 10 PRODUCTS BY REVENUE =====")
print(top_products)
# Save Top 10 Products Report

top_products.to_csv(
    "reports/top_10_products.csv",
    header=["Total Revenue"]
)

print("\nTop 10 Products Report Saved Successfully!")
# Revenue by Country

country_sales = df.groupby("Country")["Revenue"].sum()

top_countries = country_sales.sort_values(
    ascending=False
).head(10)

print("\n===== TOP 10 COUNTRIES BY REVENUE =====")
print(top_countries)

# Save Country Revenue Report

top_countries.to_csv(
    "reports/top_10_countries.csv",
    header=["Total Revenue"]
)

print("\nTop 10 Countries Report Saved Successfully!")
# Monthly Sales Analysis

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)

# Save Monthly Sales Report

monthly_sales.to_csv(
    "reports/monthly_sales.csv",
    header=["Total Revenue"]
)

print("\nMonthly Sales Report Saved Successfully!")
# Highest Revenue Month

highest_month = monthly_sales.idxmax()
highest_revenue = monthly_sales.max()

print("\n===== BEST SALES MONTH =====")
print("Month:", highest_month)
print("Revenue:", round(highest_revenue, 2))

