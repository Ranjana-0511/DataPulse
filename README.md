# DataPulse | End-to-End Retail Sales & Customer Analytics

### A 70-Day Data Analytics Project | Turning Retail Data into Business Intelligence

DataPulse is an end-to-end retail data analytics project developed using Python to transform raw transactional data into meaningful business insights.

The project explores retail sales performance, customer purchasing behaviour, product trends, regional contributions, customer segmentation, and sales forecasting through structured data analysis and visualization.

The objective is to demonstrate how data analytics can support data-driven business decisions, improve customer understanding, and identify opportunities for business growth.

---

## Project Overview

| Metric | Value |
|---|---:|
| Total Revenue | £10.64 Million |
| Total Transactions | 19,960 |
| Total Customers | 4,338 |
| Total Products | 3,922 |
| Countries Analysed | 38 |
| Average Order Value | £533.17 |
| Project Duration | 70 Days |

---

## Business Objectives

- Evaluate overall retail sales and revenue performance.
- Identify monthly and regional sales trends.
- Understand customer purchasing patterns and behaviour.
- Identify high-value, loyal, and at-risk customer segments.
- Evaluate product demand and sales contribution.
- Estimate Customer Lifetime Value (CLV).
- Develop exploratory sales forecasting models.
- Present business insights through visual reports and a final dashboard.

---

## Technical Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Machine Learning | Scikit-learn |
| Forecasting | Regression Models, Moving Average |
| Data Storage | CSV |
| Version Control | Git, GitHub |

---

## Analytical Modules

### 1. Sales Performance Analysis
- Overall revenue and transaction analysis.
- Monthly and yearly sales trends.
- Country-wise and regional revenue analysis.
- Average order value analysis.
- Revenue contribution analysis.

### 2. Customer Analytics
- Customer purchasing frequency.
- Customer revenue contribution.
- Customer retention analysis.
- RFM (Recency, Frequency, Monetary) analysis.
- Customer segmentation.
- Customer Lifetime Value estimation.

**Customer Segments Identified:**
- Champions
- Loyal Customers
- At Risk
- Recent Customers
- Regular Customers

### 3. Product Performance Analysis
- Top-performing products.
- Lowest-performing products.
- Product demand and quantity analysis.
- Product revenue contribution.
- Returns and cancellations analysis.
- Estimated product profitability.

### 4. Predictive Analytics & Forecasting
Implemented and explored multiple forecasting approaches:

- Linear Regression
- Decision Tree Regression
- Random Forest Regression
- Moving Average Forecasting

These models were explored to understand sales trends and estimate future sales performance.

### 5. Data Visualization & Reporting
- Sales performance charts.
- Customer segmentation visualizations.
- Product performance reports.
- Regional sales visualizations.
- Forecasting comparison charts.
- Final DataPulse analytics dashboard.

---

## Key Business Insights

The analysis provides insights into:

- Revenue distribution across different countries and regions.
- Customer groups contributing significantly to overall revenue.
- Product-level sales performance and demand patterns.
- Differences in customer purchasing behaviour.
- Opportunities to improve customer retention.
- Potential areas for sales and marketing optimization.

RFM analysis identified five customer segments, providing a structured approach to understanding customer value and engagement.

---

## Project Architecture

```text
DataPulse/
│
├── data/
│   └── processed/
│
├── reports/
│   ├── CSV Analysis Reports/
│   ├── Visualization Charts/
│   ├── Final Dashboard/
│   └── DATAPULSE_PROJECT_SUMMARY.md
│
├── src/
│   ├── Sales Analysis/
│   ├── Customer Analytics/
│   ├── Product Analysis/
│   ├── Forecasting/
│   └── datapulse_final_dashboard.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation & Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Ranjana-0511/DataPulse.git
```

### Step 2: Navigate to the Project

```bash
cd DataPulse
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add the Dataset

Place the required retail dataset in the expected data directory.

### Step 6: Run the Dashboard

```bash
python src/datapulse_final_dashboard.py
```

---

## Important Considerations

- The original dataset is excluded from the repository.
- Profitability values are estimates based on an assumed cost percentage.
- Sales forecasting is exploratory and uses a limited number of monthly observations.
- CLV is an annualized revenue estimate based on observed customer activity, not predicted lifetime profit.

---

## Skills Demonstrated

- Python Programming
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Business Intelligence
- Customer Segmentation
- RFM Analysis
- Customer Lifetime Value
- Predictive Analytics
- Sales Forecasting
- Data Visualization
- Analytical Problem Solving

---

## Project Development Journey

**70 Days of Continuous Development**

DataPulse was developed through a structured 70-day learning and implementation journey, covering multiple stages of data analytics from raw data preparation to business insights and dashboard development.

---

## Future Enhancements

- Interactive Power BI dashboard integration.
- Advanced customer churn prediction.
- Improved forecasting with additional historical data.
- Automated data processing pipelines.
- Deployment as an interactive analytics application.

---

## Author

**Ranjana S.**

B.Tech – Artificial Intelligence and Data Science

Aspiring Data Analyst

**Technical Interests:** Python | SQL | Excel | Power BI | Machine Learning

---

*DataPulse — Transforming Data into Decisions.*