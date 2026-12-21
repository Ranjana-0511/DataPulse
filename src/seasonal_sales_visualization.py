
import pandas as pd
import matplotlib.pyplot as plt

# Load seasonal sales data
df = pd.read_csv("reports/seasonal_sales.csv")

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    df["Season"],
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Seasonal Sales Revenue Analysis")
plt.xlabel("Season")
plt.ylabel("Total Revenue")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/seasonal_sales_chart.png")

plt.show()

print("Seasonal sales visualization created successfully!")
