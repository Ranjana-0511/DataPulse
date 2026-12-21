
import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------
# DAY 68: CUSTOMER MARKETING STRATEGY
# -----------------------------------------

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load Day 67 RFM report
df = pd.read_csv("reports/customer_rfm_analysis.csv")

print("Day 67 RFM Report Loaded Successfully!")

# -----------------------------------------
# TASK 1: CUSTOMER SEGMENT ANALYSIS
# -----------------------------------------

segment_summary = df.groupby(
    "Customer_Segment"
).agg(
    Customer_Count=("CustomerID", "count"),
    Total_Revenue=("Monetary", "sum"),
    Average_Revenue=("Monetary", "mean"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean")
).reset_index()

total_customers = segment_summary["Customer_Count"].sum()
total_revenue = segment_summary["Total_Revenue"].sum()

segment_summary["Customer_Percentage"] = (
    segment_summary["Customer_Count"] / total_customers
) * 100

segment_summary["Revenue_Contribution_Percentage"] = (
    segment_summary["Total_Revenue"] / total_revenue
) * 100

print("\nCustomer Segment Summary")
print("------------------------")
print(segment_summary.round(2).to_string(index=False))

# -----------------------------------------
# TASK 2: MARKETING STRATEGY
# -----------------------------------------

marketing_strategies = {
    "Champions": "VIP rewards, early access, loyalty benefits and referral programs.",
    "Loyal Customers": "Loyalty points, personalized offers and membership rewards.",
    "Recent Customers": "Welcome emails, first repeat-purchase discounts and product suggestions.",
    "At Risk": "Win-back campaigns, special discounts and personalized reminders.",
    "Regular Customers": "Product recommendations, seasonal offers and repeat-purchase incentives."
}

df["Marketing_Strategy"] = df["Customer_Segment"].map(
    marketing_strategies
)

print("\nMarketing Strategy Recommendations")
print("----------------------------------")

for segment, strategy in marketing_strategies.items():
    print(f"\n{segment}:")
    print(strategy)

# -----------------------------------------
# TASK 3: CUSTOMER MARKETING PRIORITY
# -----------------------------------------

priority_mapping = {
    "Champions": "High",
    "At Risk": "High",
    "Loyal Customers": "Medium",
    "Recent Customers": "Medium",
    "Regular Customers": "Medium"
}

df["Marketing_Priority"] = df["Customer_Segment"].map(
    priority_mapping
)

priority_summary = df.groupby(
    "Marketing_Priority"
).agg(
    Customer_Count=("CustomerID", "count"),
    Total_Revenue=("Monetary", "sum")
).reset_index()

priority_summary["Customer_Percentage"] = (
    priority_summary["Customer_Count"] / total_customers
) * 100

priority_summary["Revenue_Contribution_Percentage"] = (
    priority_summary["Total_Revenue"] / total_revenue
) * 100

print("\nMarketing Priority Summary")
print("--------------------------")
print(priority_summary.round(2).to_string(index=False))

# -----------------------------------------
# TASK 4: SAVE REPORTS
# -----------------------------------------

segment_summary.to_csv(
    "reports/customer_marketing_segment_summary.csv",
    index=False
)

df.to_csv(
    "reports/customer_marketing_strategy.csv",
    index=False
)

priority_summary.to_csv(
    "reports/customer_marketing_priority_summary.csv",
    index=False
)

# -----------------------------------------
# VISUALIZATION 1: CUSTOMER SEGMENTS
# -----------------------------------------

plt.figure(figsize=(9, 6))

plt.bar(
    segment_summary["Customer_Segment"],
    segment_summary["Customer_Count"]
)

plt.title("Customer Count by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig(
    "reports/customer_marketing_segments.png"
)
plt.close()

print("\nCustomer marketing segment chart created!")

# -----------------------------------------
# VISUALIZATION 2: REVENUE CONTRIBUTION
# -----------------------------------------

plt.figure(figsize=(8, 6))

plt.pie(
    segment_summary["Total_Revenue"],
    labels=segment_summary["Customer_Segment"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by Customer Segment")
plt.tight_layout()

plt.savefig(
    "reports/customer_marketing_revenue_contribution.png"
)
plt.close()

print("Customer marketing revenue chart created!")

# -----------------------------------------
# VISUALIZATION 3: MARKETING PRIORITY
# -----------------------------------------

plt.figure(figsize=(8, 6))

plt.bar(
    priority_summary["Marketing_Priority"],
    priority_summary["Customer_Count"]
)

plt.title("Customers by Marketing Priority")
plt.xlabel("Marketing Priority")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig(
    "reports/customer_marketing_priority.png"
)
plt.close()

print("Customer marketing priority chart created!")

print("\nAll Day 68 marketing strategy reports saved successfully!")
