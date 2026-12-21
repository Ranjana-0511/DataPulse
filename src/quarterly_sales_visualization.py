
import pandas as pd
import matplotlib.pyplot as plt

# Load quarterly sales data
df = pd.read_csv("reports/quarterly_sales.csv")

# Create quarter labels
df["Quarter_Name"] = df["Quarter"].apply(
    lambda q: f"Q{int(q)}"
)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    df["Quarter_Name"],
    df["Revenue"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Quarterly Sales Revenue Analysis")
plt.xlabel("Quarter")
plt.ylabel("Total Revenue")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
plt.savefig("reports/quarterly_sales_chart.png")

plt.show()

print("Quarterly sales visualization created successfully!")
