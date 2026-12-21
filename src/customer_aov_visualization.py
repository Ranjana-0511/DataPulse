
import pandas as pd
import matplotlib.pyplot as plt

# Load customer AOV data
df = pd.read_csv("reports/customer_average_order_value.csv")

# Select top 10 customers
top_10 = df.head(10).copy()

# Convert CustomerID to string
top_10["CustomerID"] = top_10["CustomerID"].astype(str)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_10["CustomerID"],
    top_10["Average_Order_Value"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Top 10 Customers by Average Order Value")
plt.xlabel("Customer ID")
plt.ylabel("Average Order Value")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/customer_aov_chart.png")

plt.show()

print("Customer AOV visualization created successfully!")
