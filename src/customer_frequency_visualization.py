
import pandas as pd
import matplotlib.pyplot as plt

# Load customer frequency data
df = pd.read_csv("reports/customer_purchase_frequency.csv")

# Select top 10 customers
top_10 = df.head(10).copy()

# Convert CustomerID to string
top_10["CustomerID"] = top_10["CustomerID"].astype(str)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10["CustomerID"],
    top_10["Purchase_Frequency"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Top 10 Customers by Purchase Frequency")
plt.xlabel("Customer ID")
plt.ylabel("Number of Purchases")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/customer_frequency_chart.png")

plt.show()

print("Customer frequency visualization created successfully!")
