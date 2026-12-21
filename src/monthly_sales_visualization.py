
import pandas as pd
import matplotlib.pyplot as plt

# Load monthly sales data
df = pd.read_csv("reports/monthly_sales_trend.csv")

# Monthly Revenue Bar Chart
plt.figure(figsize=(12, 6))

plt.bar(df["Month"], df["Monthly_Revenue"], color="skyblue")

plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/monthly_sales_bar_chart.png")
plt.show()

# Monthly Revenue Line Chart
plt.figure(figsize=(12, 6))

plt.plot(
    df["Month"],
    df["Monthly_Revenue"],
    marker="o",
    color="green"
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/monthly_sales_line_chart.png")
plt.show()

print("Monthly sales charts created successfully!")
