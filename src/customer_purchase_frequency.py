
import pandas as pd

# Load dataset
df = pd.read_csv("data/processed/online_retail_improved.csv")

# Remove rows without CustomerID
df = df.dropna(subset=["CustomerID"])

# Calculate purchase frequency
customer_frequency = (
    df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .reset_index()
)

customer_frequency.columns = [
    "CustomerID",
    "Purchase_Frequency"
]

# Sort by purchase frequency
customer_frequency = customer_frequency.sort_values(
    "Purchase_Frequency",
    ascending=False
)

# Save report
customer_frequency.to_csv(
    "reports/customer_purchase_frequency.csv",
    index=False
)

# Display top 10 customers
print("Top 10 Customers by Purchase Frequency:")
print(customer_frequency.head(10))

print("\nTotal Unique Customers:", len(customer_frequency))

print("\nCustomer purchase frequency analysis completed successfully!")
# Customer Segmentation

def categorize_customer(frequency):
    if frequency >= 10:
        return "High"
    elif frequency >= 5:
        return "Medium"
    else:
        return "Low"

customer_frequency["Customer_Segment"] = (
    customer_frequency["Purchase_Frequency"]
    .apply(categorize_customer)
)

# Save segmentation report
customer_frequency.to_csv(
    "reports/customer_segmentation.csv",
    index=False
)

print("\nCustomer Segmentation:")
print(customer_frequency["Customer_Segment"].value_counts())
import matplotlib.pyplot as plt

# Count customers in each segment
segment_counts = customer_frequency[
    "Customer_Segment"
].value_counts()

# Create bar chart
plt.figure(figsize=(8, 5))

segment_counts.plot(
    kind="bar",
    title="Customer Purchase Frequency Segmentation"
)

plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
plt.savefig(
    "reports/customer_frequency_segmentation.png"
)

plt.show()

print("Customer frequency chart created successfully!")
# Top 10 Customer Visualization

top_customers = customer_frequency.head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_customers["CustomerID"].astype(str),
    top_customers["Purchase_Frequency"]
)

plt.title("Top 10 Customers by Purchase Frequency")
plt.xlabel("Customer ID")
plt.ylabel("Number of Purchases")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/top_10_customer_frequency.png")

plt.show()

print("Top 10 customer chart created successfully!")