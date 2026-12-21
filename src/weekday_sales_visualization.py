
import pandas as pd
import matplotlib.pyplot as plt

# Load weekday sales data
df = pd.read_csv("reports/weekday_sales.csv")

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    df["Day"],
    df["Revenue"],
    color="skyblue"
)

plt.title("Sales Revenue by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30)

plt.tight_layout()

# Save chart
plt.savefig("reports/weekday_sales_chart.png")

plt.show()

print("Weekday sales visualization created successfully!")
