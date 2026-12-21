
import pandas as pd
import matplotlib.pyplot as plt

# Load top 10 customers
df = pd.read_csv("reports/top_10_customers.csv")

# Sort revenue in ascending order
df = df.sort_values(by="Revenue", ascending=True)

# Convert CustomerID to string
df["CustomerID"] = df["CustomerID"].astype(str)

# Create horizontal bar chart
plt.figure(figsize=(12, 7))

plt.barh(
    df["CustomerID"],
    df["Revenue"],
    color="skyblue"
)

plt.title("Top 10 Customers by Sales Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Customer ID")

plt.tight_layout()

# Save chart
plt.savefig("reports/top_10_customers_chart.png")

plt.show()

print("Customer sales visualization created successfully!")
