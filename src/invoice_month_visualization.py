
import pandas as pd
import matplotlib.pyplot as plt

# Load invoice month sales data
df = pd.read_csv("reports/invoice_month_sales.csv")

# Month names
month_names = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

# Convert month numbers to names
df["Month_Name"] = df["Invoice_Month"].apply(
    lambda month: month_names[int(month) - 1]
)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    df["Month_Name"],
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Monthly Revenue by Invoice Month")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/invoice_month_sales_chart.png")

plt.show()

print("Invoice month visualization created successfully!")
