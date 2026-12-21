
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------
# DAY 69: CUSTOMER LIFETIME VALUE ANALYSIS
# -----------------------------------------

os.makedirs("reports", exist_ok=True)

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

print("Dataset Loaded Successfully!")

# -----------------------------------------
# TASK 1: DATA CLEANING
# -----------------------------------------

df = df.dropna(
    subset=["CustomerID", "InvoiceNo", "InvoiceDate"]
).copy()

df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Remove cancellations and invalid sales
df = df[
    (~df["InvoiceNo"].str.startswith("C")) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Calculate complete dataset observation period
start_date = df["InvoiceDate"].min()
end_date = df["InvoiceDate"].max()

observation_days = (end_date - start_date).days + 1
observation_years = observation_days / 365.25

print("\nDataset Observation Period")
print("--------------------------")
print("Start Date:", start_date)
print("End Date:", end_date)
print("Observation Days:", observation_days)
print("Observation Years:", round(observation_years, 2))

# -----------------------------------------
# TASK 2: CUSTOMER REVENUE ANALYSIS
# -----------------------------------------

customer_clv = df.groupby("CustomerID").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Transactions=("InvoiceNo", "nunique"),
    Total_Quantity=("Quantity", "sum"),
    First_Purchase=("InvoiceDate", "min"),
    Last_Purchase=("InvoiceDate", "max")
).reset_index()

# Calculate customer purchase value
customer_clv["Average_Purchase_Value"] = (
    customer_clv["Total_Revenue"] /
    customer_clv["Total_Transactions"]
)

# Calculate observed annualized revenue
# Same observation period for every customer
customer_clv["Estimated_CLV"] = (
    customer_clv["Total_Revenue"] /
    observation_years
)

# -----------------------------------------
# TASK 3: CLV SEGMENTATION
# -----------------------------------------

customer_clv["CLV_Segment"] = pd.cut(
    customer_clv["Estimated_CLV"],
    bins=[-1, 1000, 5000, float("inf")],
    labels=["Low CLV", "Medium CLV", "High CLV"]
)

customer_clv = customer_clv.sort_values(
    by="Estimated_CLV",
    ascending=False
)

print("\nCustomer Lifetime Value Analysis")
print("--------------------------------")

print("Total Customers:", len(customer_clv))

print(
    "Total Revenue: £",
    round(customer_clv["Total_Revenue"].sum(), 2)
)

print(
    "Average Customer Revenue: £",
    round(customer_clv["Total_Revenue"].mean(), 2)
)

print(
    "Average Annualized Customer Revenue: £",
    round(customer_clv["Estimated_CLV"].mean(), 2)
)

# -----------------------------------------
# TOP 10 CUSTOMERS
# -----------------------------------------

print("\nTop 10 Customers by Annualized Revenue Value")
print("--------------------------------------------")

print(
    customer_clv[
        [
            "CustomerID",
            "Total_Revenue",
            "Total_Transactions",
            "Average_Purchase_Value",
            "Estimated_CLV"
        ]
    ].head(10).round(2).to_string(index=False)
)

# -----------------------------------------
# TASK 4: CLV SEGMENT ANALYSIS
# -----------------------------------------

clv_summary = customer_clv.groupby(
    "CLV_Segment",
    observed=False
).agg(
    Customer_Count=("CustomerID", "count"),
    Total_Revenue=("Total_Revenue", "sum"),
    Average_CLV=("Estimated_CLV", "mean")
).reset_index()

clv_summary["Customer_Percentage"] = (
    clv_summary["Customer_Count"] /
    len(customer_clv)
) * 100

clv_summary["Revenue_Contribution_Percentage"] = (
    clv_summary["Total_Revenue"] /
    customer_clv["Total_Revenue"].sum()
) * 100

print("\nCustomer CLV Segment Analysis")
print("------------------------------")
print(clv_summary.round(2).to_string(index=False))

# -----------------------------------------
# SAVE CSV REPORTS
# -----------------------------------------

customer_clv.to_csv(
    "reports/customer_lifetime_value.csv",
    index=False
)

clv_summary.to_csv(
    "reports/customer_clv_segment_summary.csv",
    index=False
)

customer_clv.head(10).to_csv(
    "reports/top_10_customers_by_clv.csv",
    index=False
)

print("\nAll CLV CSV reports saved successfully!")

# -----------------------------------------
# CHART 1: TOP 10 CUSTOMERS
# -----------------------------------------

top_10 = customer_clv.head(10).sort_values(
    by="Estimated_CLV"
)

plt.figure(figsize=(10, 6))

plt.barh(
    top_10["CustomerID"].astype(str),
    top_10["Estimated_CLV"]
)

plt.title("Top 10 Customers by Annualized Revenue Value")
plt.xlabel("Annualized Revenue (£)")
plt.ylabel("Customer ID")
plt.tight_layout()

plt.savefig(
    "reports/top_10_customers_clv.png"
)
plt.close()

print("Top 10 CLV chart created successfully!")

# -----------------------------------------
# CHART 2: CUSTOMER CLV SEGMENTS
# -----------------------------------------

plt.figure(figsize=(8, 6))

plt.bar(
    clv_summary["CLV_Segment"].astype(str),
    clv_summary["Customer_Count"]
)

plt.title("Customer Distribution by CLV Segment")
plt.xlabel("CLV Segment")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "reports/customer_clv_segment_distribution.png"
)
plt.close()

print("CLV segment chart created successfully!")

# -----------------------------------------
# CHART 3: REVENUE CONTRIBUTION
# -----------------------------------------

plt.figure(figsize=(8, 6))

plt.pie(
    clv_summary["Total_Revenue"],
    labels=clv_summary["CLV_Segment"].astype(str),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by CLV Segment")
plt.tight_layout()

plt.savefig(
    "reports/customer_clv_revenue_contribution.png"
)
plt.close()

print("CLV revenue chart created successfully!")

print("\nAll Day 69 CLV analysis reports saved successfully!")

