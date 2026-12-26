from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

# =========================================================
# DATAPULSE - PROFESSIONAL ANALYTICS PLATFORM
# =========================================================
st.set_page_config(
    page_title="DataPulse | Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

NAVY = "#142D4E"
BLUE = "#2563EB"
TEXT = "#203047"


# =========================================================
# PROFESSIONAL THEME - HIGH CONTRAST / CLEAR TEXT
# =========================================================
st.markdown("""
<style>
    .stApp {
        background: #F4F7FC;
        color: #203047;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #172B4D 0%, #123B70 100%);
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMarkdown p {
        color: #FFFFFF !important;
        font-weight: 650 !important;
    }

    /* Date input and text fields: bright white background, dark readable text */
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] [data-baseweb="input"] input {
        background-color: #FFFFFF !important;
        color: #142D4E !important;
        -webkit-text-fill-color: #142D4E !important;
        font-weight: 700 !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebar"] [data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border: 2px solid #93C5FD !important;
        border-radius: 10px !important;
    }

    /* Country and customer segment dropdowns */
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 2px solid #93C5FD !important;
        border-radius: 10px !important;
        min-height: 46px !important;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-testid="stSidebar"] [data-baseweb="select"] span,
    [data-testid="stSidebar"] [data-baseweb="select"] input {
        color: #142D4E !important;
        -webkit-text-fill-color: #142D4E !important;
        font-weight: 700 !important;
        opacity: 1 !important;
    }

    /* Calendar icon and dropdown arrow */
    [data-testid="stSidebar"] [data-baseweb="input"] svg,
    [data-testid="stSidebar"] [data-baseweb="select"] svg {
        fill: #142D4E !important;
        color: #142D4E !important;
    }

    /* Dropdown popup */
    [role="listbox"],
    [role="option"] {
        background-color: #FFFFFF !important;
        color: #142D4E !important;
    }

    [role="option"] * {
        color: #142D4E !important;
        font-weight: 600 !important;
    }

    [data-testid="stSidebar"] hr {
        border-color: #7896BB !important;
    }

    .main-title {
        color: #142D4E;
        font-size: 32px;
        font-weight: 850;
        margin-bottom: 3px;
    }

    .sub-title {
        color: #52657F;
        font-size: 14px;
        margin-bottom: 22px;
    }

    .section-title {
        color: #142D4E;
        font-size: 23px;
        font-weight: 800;
        margin: 14px 0 8px 0;
    }

    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #D9E4F2;
        border-left: 5px solid #2563EB;
        border-radius: 13px;
        padding: 17px 18px;
        min-height: 108px;
        box-shadow: 0 4px 14px rgba(20,45,78,0.07);
    }

    .kpi-label {
        color: #52657F;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 9px;
    }

    .kpi-value {
        color: #142D4E;
        font-size: 24px;
        font-weight: 850;
        overflow-wrap: anywhere;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #D9E4F2;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 3px 12px rgba(20,45,78,0.05);
    }

    div[data-testid="stMetricLabel"] {
        color: #52657F !important;
    }

    div[data-testid="stMetricValue"] {
        color: #142D4E !important;
        font-weight: 800 !important;
    }

    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #E0E8F2;
        border-radius: 10px;
    }

    .footer {
        color: #718096;
        text-align: center;
        font-size: 12px;
        padding: 25px 0 10px 0;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA HELPERS
# =========================================================
@st.cache_data
def load_csv(filename):
    path = REPORTS_DIR / filename
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


def load_image(filename):
    path = REPORTS_DIR / filename
    if path.exists():
        st.image(str(path), use_container_width=True)
    else:
        st.caption(f"Optional report image not found: {filename}")


def show_table(df, title="View data"):
    if df.empty:
        st.info("No data available.")
        return
    with st.expander(title):
        st.dataframe(df, use_container_width=True, hide_index=True)


def show_download(df, filename):
    if not df.empty:
        st.download_button(
            label=f"Download {filename}",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv",
            key=f"download_{filename}"
        )


def section_header(title, description):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )
    st.caption(description)


def show_kpis(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


def show_chart(filename, x, y, title, chart_type="bar"):
    df = apply_filters(load_csv(filename))
    if df.empty:
        st.info(f"No data available for {title}.")
        return
    if x not in df.columns or y not in df.columns:
        st.warning(f"Expected columns '{x}' and '{y}' were not found in {filename}.")
        return

    df = df.dropna(subset=[x, y]).copy()
    if df.empty:
        st.info(f"No usable records for {title}.")
        return

    df[y] = pd.to_numeric(df[y], errors="coerce")
    df = df.dropna(subset=[y])
    if df.empty:
        st.info(f"No numeric values available for {title}.")
        return

    if chart_type == "line":
        fig = px.line(df, x=x, y=y, title=title, markers=True)
    elif chart_type == "pie":
        fig = px.pie(df, names=x, values=y, title=title, hole=0.42)
    else:
        fig = px.bar(df, x=x, y=y, title=title, color_discrete_sequence=[BLUE])

    fig.update_layout(
        template="plotly_white",
        title_font=dict(size=17, color=NAVY),
        font=dict(color=TEXT),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=20, r=20, t=55, b=25),
        height=390
    )
    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# GLOBAL FILTER DATA
# =========================================================
daily_filter_data = load_csv("daily_sales.csv")
country_filter_data = load_csv("country_sales_performance.csv")
segment_filter_data = load_csv("advanced_customer_segment_analysis.csv")

date_min = date_max = None
if not daily_filter_data.empty and "Date" in daily_filter_data.columns:
    parsed = pd.to_datetime(daily_filter_data["Date"], errors="coerce").dropna()
    if not parsed.empty:
        date_min, date_max = parsed.min().date(), parsed.max().date()

country_options = ["All Countries"]
if not country_filter_data.empty and "Country" in country_filter_data.columns:
    country_options += sorted(country_filter_data["Country"].dropna().astype(str).unique())

segment_options = ["All Segments"]
if not segment_filter_data.empty and "Customer_Segment" in segment_filter_data.columns:
    segment_options += sorted(
        segment_filter_data["Customer_Segment"].dropna().astype(str).unique()
    )


# =========================================================
# SIDEBAR NAVIGATION AND FILTERS
# =========================================================
with st.sidebar:
    st.markdown("## 📊 DataPulse")
    st.markdown("**AI-Powered Data Quality & Intelligence**")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Sales Intelligence",
            "Customer Intelligence",
            "Product Intelligence",
            "Predictive Analytics",
            "Regional Insights",
            "Data Quality",
            "Reports & Downloads"
        ]
    )

    st.divider()
    st.markdown("### 🎛️ Global Filters")

    selected_dates = None
    if date_min and date_max:
        selected_dates = st.date_input(
            "Date Range",
            value=(date_min, date_max),
            min_value=date_min,
            max_value=date_max,
            key="global_date_range"
        )
    else:
        st.caption("Date filter is unavailable for the current reports.")

    selected_country = st.selectbox(
        "Country",
        country_options,
        key="global_country"
    )

    selected_segment = st.selectbox(
        "Customer Segment",
        segment_options,
        key="global_segment"
    )

    st.divider()
    st.caption("DataPulse Analytics Platform")


# =========================================================
# FILTER APPLICATION
# =========================================================
def apply_filters(df):
    if df.empty:
        return df

    result = df.copy()

    if selected_country != "All Countries" and "Country" in result.columns:
        result = result[result["Country"].astype(str) == selected_country]

    if selected_segment != "All Segments":
        for col in ["Customer_Segment", "CLV_Segment"]:
            if col in result.columns:
                result = result[result[col].astype(str) == selected_segment]

    if (
        selected_dates
        and isinstance(selected_dates, (tuple, list))
        and len(selected_dates) == 2
    ):
        for col in ["Date", "InvoiceDate", "Month"]:
            if col in result.columns:
                parsed = pd.to_datetime(result[col], errors="coerce")
                start = pd.Timestamp(selected_dates[0])
                end = pd.Timestamp(selected_dates[1]) + pd.Timedelta(days=1)
                result = result[parsed.ge(start) & parsed.lt(end)]
                break

    return result


def get_metric(filename, metric_name):
    df = load_csv(filename)
    if df.empty or not {"Metric", "Value"}.issubset(df.columns):
        return "N/A"
    rows = df[df["Metric"].astype(str).str.lower() == metric_name.lower()]
    return str(rows.iloc[0]["Value"]) if not rows.empty else "N/A"


# =========================================================
# PAGE HEADER
# =========================================================
st.markdown(
    '<div class="main-title">DataPulse Analytics Platform</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">Advanced AI-Powered Data Quality & Business Intelligence</div>',
    unsafe_allow_html=True
)


# =========================================================
# 1. OVERVIEW
# =========================================================
if page == "Overview":
    section_header("Executive Overview", "A high-level view of retail business performance.")

    kpi = load_csv("datapulse_final_kpi_summary.csv")
    if not kpi.empty and {"Metric", "Value"}.issubset(kpi.columns):
        items = [(str(r["Metric"]), str(r["Value"])) for _, r in kpi.head(4).iterrows()]
        show_kpis(items)
    else:
        st.info("KPI summary is not available.")

    st.markdown("### 📈 Business Performance")
    c1, c2 = st.columns(2)
    with c1:
        show_chart("monthly_sales.csv", "Month", "Total Revenue", "Monthly Revenue Trend", "line")
    with c2:
        show_chart(
            "advanced_customer_segment_analysis.csv",
            "Customer_Segment", "Customer_Count",
            "Customer Segment Distribution"
        )

    st.markdown("### 🏆 Project Highlights")
    c1, c2 = st.columns(2)
    with c1:
        load_image("datapulse_final_dashboard.png")
    with c2:
        load_image("advanced_customer_segment_distribution.png")


# =========================================================
# 2. SALES INTELLIGENCE
# =========================================================
elif page == "Sales Intelligence":
    section_header("Sales Intelligence", "Explore revenue trends across different time periods.")

    monthly = apply_filters(load_csv("monthly_sales.csv"))
    daily = apply_filters(load_csv("daily_sales.csv"))
    yearly = apply_filters(load_csv("yearly_sales.csv"))

    monthly_total = (
        pd.to_numeric(monthly["Total Revenue"], errors="coerce").sum()
        if "Total Revenue" in monthly.columns else 0
    )
    show_kpis([
        ("Monthly Revenue Total", f"{monthly_total:,.2f}"),
        ("Daily Records", f"{len(daily):,}"),
        ("Yearly Records", f"{len(yearly):,}")
    ])

    c1, c2 = st.columns(2)
    with c1:
        show_chart("daily_sales.csv", "Date", "Daily_Revenue", "Daily Sales Trend", "line")
    with c2:
        show_chart("weekly_sales.csv", "Week", "Weekly_Revenue", "Weekly Sales Trend")

    c1, c2 = st.columns(2)
    with c1:
        show_chart("monthly_sales.csv", "Month", "Total Revenue", "Monthly Revenue", "line")
    with c2:
        show_chart("quarterly_sales.csv", "Quarter", "Revenue", "Quarterly Revenue")

    c1, c2 = st.columns(2)
    with c1:
        show_chart("yearly_sales.csv", "Year", "Revenue", "Yearly Revenue")
    with c2:
        show_chart("seasonal_sales.csv", "Season", "Revenue", "Seasonal Sales")

    c1, c2 = st.columns(2)
    with c1:
        show_chart("weekday_sales.csv", "Day", "Revenue", "Weekday Sales")
    with c2:
        show_chart("hourly_sales.csv", "Hour", "Revenue", "Hourly Sales")

    st.markdown("### Existing Sales Charts")
    c1, c2 = st.columns(2)
    with c1:
        load_image("monthly_sales_chart.png")
        load_image("monthly_sales_growth_trend.png")
        load_image("daily_sales.png")
    with c2:
        load_image("weekly_sales.png")
        load_image("quarterly_sales_chart.png")
        load_image("hourly_sales_chart.png")

    show_table(monthly, "Monthly sales data")
    show_download(monthly, "monthly_sales.csv")


# =========================================================
# 3. CUSTOMER INTELLIGENCE
# =========================================================
elif page == "Customer Intelligence":
    section_header(
        "Customer Intelligence",
        "Understand customer value, behaviour, retention and segmentation."
    )

    rfm = apply_filters(load_csv("customer_rfm_segment_summary.csv"))
    clv = apply_filters(load_csv("customer_clv_segment_summary.csv"))
    marketing = apply_filters(load_csv("customer_marketing_segment_summary.csv"))

    customer_count = (
        int(pd.to_numeric(rfm["Customer_Count"], errors="coerce").sum())
        if "Customer_Count" in rfm.columns else 0
    )
    avg_clv = (
        pd.to_numeric(clv["Average_CLV"], errors="coerce").mean()
        if "Average_CLV" in clv.columns else 0
    )

    show_kpis([
        ("Customers in RFM Summary", f"{customer_count:,}"),
        ("Average CLV", f"{avg_clv:,.2f}"),
        ("RFM Segments", f"{len(rfm):,}")
    ])

    st.markdown("### Customer Segmentation")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "customer_rfm_segment_summary.csv",
            "Customer_Segment", "Customer_Count",
            "RFM Customer Segments"
        )
    with c2:
        show_chart(
            "customer_clv_segment_summary.csv",
            "CLV_Segment", "Customer_Count",
            "Customer Lifetime Value Segments", "pie"
        )

    st.markdown("### Customer Value & Marketing")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "customer_clv_segment_summary.csv",
            "CLV_Segment", "Average_CLV",
            "Average Customer Lifetime Value"
        )
    with c2:
        show_chart(
            "customer_marketing_segment_summary.csv",
            "Customer_Segment", "Customer_Count",
            "Marketing Segments"
        )

    st.markdown("### Customer Behaviour & Retention")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "repeat_customer_summary.csv",
            "Customer_Type", "Customer_Count",
            "Repeat Customer Analysis", "pie"
        )
    with c2:
        show_chart(
            "customer_average_order_value.csv",
            "CustomerID", "Average_Order_Value",
            "Customer Average Order Value"
        )

    st.markdown("### Existing Customer Charts")
    c1, c2 = st.columns(2)
    with c1:
        load_image("rfm_customer_segment_distribution.png")
        load_image("customer_clv_segment_distribution.png")
        load_image("customer_aov_chart.png")
    with c2:
        load_image("customer_retention_comparison.png")
        load_image("customer_marketing_segments.png")
        load_image("customer_frequency_segmentation.png")

    show_table(rfm, "RFM segment summary")
    show_table(clv, "CLV segment summary")
    show_table(marketing, "Marketing segment summary")


# =========================================================
# 4. PRODUCT INTELLIGENCE
# =========================================================
elif page == "Product Intelligence":
    section_header(
        "Product Intelligence",
        "Discover best-selling products, demand and profitability."
    )

    products = apply_filters(load_csv("top_10_products_by_revenue.csv"))
    demand = apply_filters(load_csv("product_demand_analysis.csv"))
    profit = apply_filters(load_csv("product_profitability_analysis.csv"))

    top_revenue = (
        pd.to_numeric(products["Revenue"], errors="coerce").sum()
        if "Revenue" in products.columns else 0
    )
    product_count = demand["StockCode"].nunique() if "StockCode" in demand.columns else len(demand)
    total_profit = (
        pd.to_numeric(profit["Estimated_Profit"], errors="coerce").sum()
        if "Estimated_Profit" in profit.columns else 0
    )

    show_kpis([
        ("Top 10 Product Revenue", f"{top_revenue:,.2f}"),
        ("Products Analysed", f"{product_count:,}"),
        ("Estimated Profit", f"{total_profit:,.2f}")
    ])

    st.markdown("### Product Performance")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "top_10_products_by_revenue.csv",
            "Description", "Revenue", "Top 10 Products by Revenue"
        )
    with c2:
        show_chart(
            "top_10_products_by_quantity.csv",
            "Description", "Total_Quantity_Sold",
            "Top 10 Products by Quantity"
        )

    st.markdown("### Demand & Profitability")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "product_demand_analysis.csv",
            "Description", "Total_Quantity_Sold", "Product Demand Analysis"
        )
    with c2:
        show_chart(
            "product_profitability_analysis.csv",
            "Description", "Estimated_Profit", "Product Profitability"
        )

    st.markdown("### Returns & Cancellations")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "top_10_cancelled_products.csv",
            "Description", "Cancelled_Quantity", "Top Cancelled Products"
        )
    with c2:
        show_chart(
            "cancellation_return_comparison.csv",
            "Category", "Quantity", "Cancellation & Return Comparison", "pie"
        )

    st.markdown("### Existing Product Charts")
    c1, c2 = st.columns(2)
    with c1:
        load_image("top_10_products_chart.png")
        load_image("top_10_products_by_quantity.png")
        load_image("top_10_products_estimated_profit.png")
    with c2:
        load_image("top_10_cancelled_products.png")
        load_image("top_10_products_sales_trend.png")
        load_image("sales_profitability_comparison.png")

    show_table(profit, "Product profitability data")


# =========================================================
# 5. PREDICTIVE ANALYTICS
# =========================================================
elif page == "Predictive Analytics":
    section_header(
        "Predictive Analytics",
        "Explore future sales forecasts and machine learning model performance."
    )

    forecast = apply_filters(load_csv("next_3_months_sales_forecast.csv"))
    comparison = load_csv("forecast_model_comparison.csv")

    forecast_total = (
        pd.to_numeric(forecast["Predicted_Revenue"], errors="coerce").sum()
        if "Predicted_Revenue" in forecast.columns else 0
    )

    best_model = "N/A"
    if not comparison.empty and {"Model", "MAE"}.issubset(comparison.columns):
        temp = comparison.copy()
        temp["MAE"] = pd.to_numeric(temp["MAE"], errors="coerce")
        temp = temp.dropna(subset=["MAE"])
        if not temp.empty:
            best_model = str(temp.loc[temp["MAE"].idxmin(), "Model"])

    show_kpis([
        ("Forecast Periods", f"{len(forecast):,}"),
        ("Total Forecast Revenue", f"{forecast_total:,.2f}"),
        ("Lowest MAE Model", best_model)
    ])

    st.markdown("### Sales Forecasting")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "next_3_months_sales_forecast.csv",
            "Month", "Predicted_Revenue", "Next 3 Months Sales Forecast", "line"
        )
    with c2:
        show_chart(
            "advanced_sales_forecast.csv",
            "Month", "Predicted_Revenue", "Advanced Sales Forecast", "line"
        )

    st.markdown("### Model Evaluation")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "forecast_model_comparison.csv",
            "Model", "MAE", "Model Comparison - MAE"
        )
    with c2:
        show_chart(
            "forecast_model_comparison.csv",
            "Model", "RMSE", "Model Comparison - RMSE"
        )

    st.markdown("### Actual vs Predicted Revenue")
    predictions = load_csv("forecast_model_predictions.csv")
    if not predictions.empty and "Month" in predictions.columns:
        value_cols = [c for c in predictions.columns if c != "Month"]
        melted = predictions.melt(
            id_vars="Month",
            value_vars=value_cols,
            var_name="Model",
            value_name="Revenue"
        )
        melted["Revenue"] = pd.to_numeric(melted["Revenue"], errors="coerce")
        fig = px.line(
            melted, x="Month", y="Revenue",
            color="Model", markers=True,
            title="Actual vs Predicted Revenue"
        )
        fig.update_layout(template="plotly_white", height=420)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Prediction comparison data is not available.")

    st.markdown("### Existing Forecast Charts")
    c1, c2 = st.columns(2)
    with c1:
        load_image("sales_forecasting_dashboard.png")
        load_image("sales_forecast_trend.png")
        load_image("forecast_model_mae_comparison.png")
    with c2:
        load_image("forecast_model_prediction_comparison.png")
        load_image("forecast_model_rmse_comparison.png")
        load_image("advanced_forecast_accuracy.png")

    show_table(comparison, "Forecast model comparison data")
    show_table(forecast, "Future sales forecast")


# =========================================================
# 6. REGIONAL INSIGHTS
# =========================================================
elif page == "Regional Insights":
    section_header(
        "Regional Insights",
        "Understand country-wise and region-wise sales performance."
    )

    regional = apply_filters(load_csv("regional_sales_insights.csv"))
    countries = apply_filters(load_csv("country_sales_performance.csv"))

    region_revenue = (
        pd.to_numeric(regional["Total_Revenue"], errors="coerce").sum()
        if "Total_Revenue" in regional.columns else 0
    )
    country_count = countries["Country"].nunique() if "Country" in countries.columns else 0
    region_count = regional["Region"].nunique() if "Region" in regional.columns else 0

    show_kpis([
        ("Regional Revenue", f"{region_revenue:,.2f}"),
        ("Countries Analysed", f"{country_count:,}"),
        ("Regions Analysed", f"{region_count:,}")
    ])

    st.markdown("### Regional Performance")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "regional_sales_insights.csv",
            "Region", "Total_Revenue", "Revenue by Region"
        )
    with c2:
        show_chart(
            "regional_sales_insights.csv",
            "Region", "Total_Quantity", "Quantity by Region"
        )

    st.markdown("### Country Performance")
    c1, c2 = st.columns(2)
    with c1:
        show_chart(
            "top_10_countries_by_revenue.csv",
            "Country", "Total_Revenue", "Top 10 Countries by Revenue"
        )
    with c2:
        show_chart(
            "bottom_10_countries_by_revenue.csv",
            "Country", "Total_Revenue", "Bottom 10 Countries by Revenue"
        )

    st.markdown("### Country-wise Monthly Trend")
    country_month = load_csv("country_month_sales.csv")
    if not country_month.empty and {"Country", "Month", "Revenue"}.issubset(country_month.columns):
        options = sorted(country_month["Country"].dropna().astype(str).unique())
        if selected_country != "All Countries" and selected_country in options:
            default_index = options.index(selected_country)
        else:
            default_index = 0
        if options:
            chosen = st.selectbox(
                "Choose a country for monthly trend",
                options,
                index=default_index,
                key="regional_monthly_country"
            )
            filtered = country_month[country_month["Country"].astype(str) == chosen]
            fig = px.line(
                filtered, x="Month", y="Revenue",
                markers=True, title=f"Monthly Revenue - {chosen}"
            )
            fig.update_layout(template="plotly_white", height=390)
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Country-month sales data is not available.")

    st.markdown("### Existing Regional Charts")
    c1, c2 = st.columns(2)
    with c1:
        load_image("regional_revenue_performance.png")
        load_image("top_10_countries_by_revenue.png")
    with c2:
        load_image("regional_quantity_performance.png")
        load_image("bottom_10_countries_by_revenue.png")

    show_table(regional, "Regional sales data")
    show_table(countries, "Country sales performance")


# =========================================================
# 7. DATA QUALITY
# =========================================================
elif page == "Data Quality":
    section_header(
        "Data Quality & Validation",
        "Review data completeness, validation rules and improvement results."
    )

    quality = load_csv("data_quality_report.csv")
    validation = load_csv("business_validation_report.csv")
    improvement = load_csv("data_improvement_report.csv")
    eda = load_csv("eda_summary_report.csv")

    missing_total = (
        pd.to_numeric(quality["Missing Values"], errors="coerce").sum()
        if "Missing Values" in quality.columns else 0
    )
    failed_total = (
        pd.to_numeric(validation["Failed Records"], errors="coerce").sum()
        if "Failed Records" in validation.columns else 0
    )

    show_kpis([
        ("Columns Profiled", f"{len(quality):,}"),
        ("Missing Values", f"{missing_total:,.0f}"),
        ("Validation Failures", f"{failed_total:,.0f}")
    ])

    st.markdown("### Data Quality Profile")
    show_table(quality, "Data quality report")

    st.markdown("### Business Validation")
    show_table(validation, "Business validation report")

    st.markdown("### Data Improvement")
    show_table(improvement, "Before and after improvement")

    st.markdown("### Exploratory Data Analysis")
    show_table(eda, "EDA summary")

    st.markdown("### Data Quality Records")
    c1, c2 = st.columns(2)
    with c1:
        missing = load_csv("missing_customer_records.csv")
        show_table(missing, "Missing customer records")
        show_download(missing, "missing_customer_records.csv")
    with c2:
        negative = load_csv("negative_price_records.csv")
        show_table(negative, "Negative price records")
        show_download(negative, "negative_price_records.csv")


# =========================================================
# 8. REPORTS & DOWNLOADS
# =========================================================
elif page == "Reports & Downloads":
    section_header(
        "Reports & Downloads",
        "Access existing DataPulse reports and export analysis files."
    )

    csv_files = sorted(REPORTS_DIR.glob("*.csv"))
    image_files = sorted(REPORTS_DIR.glob("*.png"))
    other_files = sorted(
        f for f in REPORTS_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in [".html", ".md"]
    )

    show_kpis([
        ("CSV Reports", f"{len(csv_files):,}"),
        ("PNG Charts", f"{len(image_files):,}"),
        ("Other Reports", f"{len(other_files):,}")
    ])

    st.markdown("### 📄 CSV Reports")
    for file in csv_files:
        df = load_csv(file.name)
        with st.expander(file.name):
            if not df.empty:
                st.dataframe(df, use_container_width=True, hide_index=True)
                st.download_button(
                    f"Download {file.name}",
                    data=df.to_csv(index=False).encode("utf-8"),
                    file_name=file.name,
                    mime="text/csv",
                    key=f"all_csv_{file.name}"
                )
            else:
                st.info("This CSV is empty or could not be read.")

    st.markdown("### 🖼️ PNG Charts")
    for file in image_files:
        with st.expander(file.name):
            st.image(str(file), use_container_width=True)

    st.markdown("### 📚 Other Project Reports")
    for file in other_files:
        with st.expander(file.name):
            if file.suffix.lower() == ".md":
                try:
                    st.markdown(file.read_text(encoding="utf-8"))
                except Exception:
                    st.info("Could not preview this report.")
            else:
                st.caption("HTML report is available in your reports folder.")
                st.code(str(file))


# =========================================================
# FOOTER
# =========================================================
st.markdown(
    '<div class="footer">DataPulse | Advanced AI-Powered Data Quality & Intelligence Platform</div>',
    unsafe_allow_html=True
)
