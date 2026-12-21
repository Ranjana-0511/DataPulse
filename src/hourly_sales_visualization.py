
import pandas as pd
import matplotlib.pyplot as plt

# Load hourly sales data
df = pd.read_csv("reports/hourly_sales.csv")

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    df["Hour"],
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Sales Revenue by Hour of the Day")
plt.xlabel("Hour of the Day")
plt.ylabel("Total Revenue")
plt.xticks(range(0, 24))
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/hourly_sales_chart.png")

plt.show()

print("Hourly sales visualization created successfully!")
