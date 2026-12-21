
import pandas as pd
import matplotlib.pyplot as plt

# Load yearly sales data
df = pd.read_csv("reports/yearly_sales.csv")

# Create bar chart
plt.figure(figsize=(9, 6))

plt.bar(
    df["Year"].astype(str),
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Yearly Sales Revenue Analysis")
plt.xlabel("Year")
plt.ylabel("Total Revenue")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/yearly_sales_chart.png")

plt.show()

print("Yearly sales visualization created successfully!")
