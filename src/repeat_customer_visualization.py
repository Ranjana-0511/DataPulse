
import pandas as pd
import matplotlib.pyplot as plt

# Load customer summary
df = pd.read_csv("reports/repeat_customer_summary.csv")

# Create pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    df["Customer_Count"],
    labels=df["Customer_Type"],
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    shadow=False
)

plt.title("Repeat vs One-Time Customers")

plt.tight_layout()

# Save chart
plt.savefig("reports/repeat_customer_chart.png")

plt.show()

print("Repeat customer visualization created successfully!")
