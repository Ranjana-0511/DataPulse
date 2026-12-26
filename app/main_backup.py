
import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="DataPulse | Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM STYLE ----------
st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
[data-testid="stSidebar"] {
    background-color: #101b35;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5eaf2;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("📊 DataPulse")
st.sidebar.caption("Advanced Analytics Platform")
st.sidebar.divider()

page = st.sidebar.radio(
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

st.sidebar.divider()
st.sidebar.caption("DataPulse | Version 2.0")

# ---------- OVERVIEW ----------
if page == "Overview":
    st.title("📊 DataPulse Analytics")
    st.write("Advanced AI-Powered Data Quality & Intelligence Platform")
    st.divider()

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", "£10.64M")
    col2.metric("Customers", "4,338")
    col3.metric("Products", "3,922")
    col4.metric("Countries", "38")

    st.divider()
    st.subheader("Platform Modules")

    modules = [
        ("💰", "Sales Intelligence", "Sales trends and performance"),
        ("👥", "Customer Intelligence", "RFM, CLV and retention"),
        ("📦", "Product Intelligence", "Product performance and demand"),
        ("🔮", "Predictive Analytics", "Forecasting and model evaluation"),
        ("🌍", "Regional Insights", "Country and regional performance"),
        ("✅", "Data Quality", "Cleaning and validation")
    ]

    cols = st.columns(3)
    for i, (icon, name, description) in enumerate(modules):
        with cols[i % 3]:
            st.markdown(f"### {icon} {name}")
            st.caption(description)

# ---------- SALES ----------
elif page == "Sales Intelligence":
    st.title("💰 Sales Intelligence")
    st.write("Explore sales performance and revenue trends.")
    st.info("Sales analysis charts will be connected in the next development stage.")

# ---------- CUSTOMERS ----------
elif page == "Customer Intelligence":
    st.title("👥 Customer Intelligence")
    st.write("Understand customer behaviour and value.")
    st.info("RFM, CLV, retention and customer analysis will be connected here.")

# ---------- PRODUCTS ----------
elif page == "Product Intelligence":
    st.title("📦 Product Intelligence")
    st.write("Explore product performance, demand and returns.")
    st.info("Product analysis charts will be connected here.")

# ---------- PREDICTIONS ----------
elif page == "Predictive Analytics":
    st.title("🔮 Predictive Analytics")
    st.write("Forecasting and predictive model performance.")
    st.info("Forecast results and model comparisons will be connected here.")

# ---------- REGIONAL ----------
elif page == "Regional Insights":
    st.title("🌍 Regional Intelligence")
    st.write("Understand sales performance across countries and regions.")
    st.info("Regional analysis charts will be connected here.")

# ---------- QUALITY ----------
elif page == "Data Quality":
    st.title("✅ Data Quality")
    st.write("Explore data cleaning, validation and quality metrics.")
    st.info("Data quality reports will be connected here.")

# ---------- REPORTS ----------
elif page == "Reports & Downloads":
    st.title("📁 Reports & Downloads")
    st.write("Access your DataPulse analysis reports.")
    st.info("Existing reports will be connected here.")

st.divider()
st.caption("DataPulse | Advanced Analytics Platform")
