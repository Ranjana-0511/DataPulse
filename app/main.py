from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

# =========================================================
# DATAPULSE | ADVANCED BUSINESS INTELLIGENCE PLATFORM
# =========================================================

st.set_page_config(
    page_title="DataPulse | Intelligence Suite",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

# =========================================================
# DESIGN SYSTEM
# =========================================================

WHITE = "#FFFFFF"
NAVY = "#174A83"
EMERALD = "#075B46"
PLUM = "#713B78"
AMBER = "#E49A16"
CORAL = "#D95745"

TEXT = "#263746"
MUTED = "#718096"
BG = "#F4F6FA"

PALETTE = [
    NAVY,
    PLUM,
    AMBER,
    CORAL,
    EMERALD,
    "#3887C9",
    "#A65C96"
]

# =========================================================
# CUSTOM PROFESSIONAL CSS
# =========================================================

st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

.stApp {
    background: #FFFFFF;
    color: #263746;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: #FFFFFF;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2.5rem;
    max-width: 1500px;
}

/* DATAPULSE - PREMIUM SIDEBAR SHELL */

[data-testid="stSidebar"] {
    background: #075B46 !important;
    border-right: 1px solid rgba(255,255,255,0.12);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.2rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: rgba(255,255,255,0.68);
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.20);
    margin: 1.1rem 0;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 7px;
}

[data-testid="stSidebar"] [role="radio"] {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 9px;
    padding: 10px 12px;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] [role="radio"]:hover {
    background: rgba(255,255,255,0.15);
    border-color: rgba(255,255,255,0.25);
}

[data-testid="stSidebar"] [role="radio"][aria-checked="true"] {
    background: rgba(255,255,255,0.19);
    border: 1px solid rgba(255,255,255,0.45);
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #075B46 !important;
}

[data-testid="stSidebar"] input {
    color: #075B46 !important;
    background: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.20);
    border-radius: 10px;
}

[data-testid="stSidebar"] [data-testid="stExpander"] summary {
    color: #FFFFFF;
    font-weight: 700;
}

.dp-brand {
    padding: 17px 14px;
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 13px;
    margin-bottom: 17px;
}

.dp-brand-name {
    color: #FFFFFF;
    font-size: 25px;
    font-weight: 900;
    letter-spacing: -0.8px;
}

.dp-brand-tag {
    color: rgba(255,255,255,0.72);
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.7px;
    margin-top: 5px;
}

.dp-nav-label {
    color: #E5C88C;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.8px;
    margin: 15px 0 8px 3px;
}

.dp-sidebar-footer {
    padding: 13px;
    background: rgba(0,0,0,0.12);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 10px;
    color: rgba(255,255,255,0.78);
    font-size: 10px;
    line-height: 1.8;
    text-align: center;
}


/* NEW WHITE HERO */

.hero {
    background: #FFFFFF;
    padding: 30px 32px;
    border-radius: 4px 18px 18px 4px;
    margin-bottom: 28px;
    color: #203047;
    border: 1px solid #E6EDE8;
    border-left: 7px solid #075B46;
    box-shadow: 0 8px 28px rgba(7,91,70,0.07);
}

.hero h1 {
    color: #075B46;
    font-size: 38px;
    font-weight: 900;
    margin: 0;
    letter-spacing: -1.5px;
}

.hero p {
    color: #718096;
    font-size: 14px;
    margin-top: 8px;
}

.hero-tag {
    color: #B7791F;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

/* SECTION HEADERS */

.section-title {
    color: #075B46;
    font-size: 25px;
    font-weight: 850;
    margin-top: 25px;
    margin-bottom: 5px;
    letter-spacing: -0.6px;
}

.section-subtitle {
    color: #718096;
    font-size: 13px;
    margin-bottom: 20px;
}

/* CREATIVE KPI CARDS */

.kpi-card {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 21px;
    min-height: 125px;
    box-shadow: 0 5px 20px rgba(30,50,40,0.045);
    border: 1px solid #E8EEE9;
    position: relative;
    overflow: hidden;
    margin-bottom: 12px;
}

.kpi-card:after {
    content: "";
    position: absolute;
    right: -18px;
    bottom: -25px;
    width: 75px;
    height: 75px;
    border-radius: 50%;
    opacity: 0.10;
    background: var(--accent);
}

.kpi-0 { --accent: #078568; border-top: 4px solid #078568; }
.kpi-1 { --accent: #E49A16; border-top: 4px solid #E49A16; }
.kpi-2 { --accent: #9255A0; border-top: 4px solid #9255A0; }
.kpi-3 { --accent: #D95745; border-top: 4px solid #D95745; }
.kpi-4 { --accent: #287F75; border-top: 4px solid #287F75; }

.kpi-label {
    color: #718096;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 12px;
}

.kpi-value {
    color: var(--accent);
    font-size: 25px;
    font-weight: 900;
    overflow-wrap: anywhere;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 17px;
    border-radius: 12px;
    border-left: 4px solid #078568;
    box-shadow: 0 4px 15px rgba(30,50,40,0.05);
    border-top: 1px solid #E8EEE9;
    border-right: 1px solid #E8EEE9;
    border-bottom: 1px solid #E8EEE9;
}

div[data-testid="stMetricValue"] {
    color: #075B46;
    font-weight: 850;
}

/* TABLES AND EXPANDERS */

div[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E2EAE4;
    border-radius: 11px;
}

[data-testid="stDataFrame"] {
    border-radius: 10px;
}

/* BUTTONS */

.stButton > button,
[data-testid="stDownloadButton"] button {
    background: #075B46;
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    padding: 9px 18px;
}

.stButton > button:hover,
[data-testid="stDownloadButton"] button:hover {
    background: #078568;
    color: #FFFFFF;
}

/* OVERVIEW INSIGHT PANELS */

.insight-panel {
    background: #F7FAF7;
    border: 1px solid #E5EEE6;
    border-radius: 13px;
    padding: 19px;
    min-height: 125px;
    margin-bottom: 12px;
}

.insight-panel h4 {
    color: #075B46;
    margin: 0 0 9px 0;
    font-size: 15px;
}

.insight-panel p {
    color: #718096;
    font-size: 12px;
    line-height: 1.7;
    margin: 0;
}

.footer {
    background: #075B46;
    color: white;
    text-align: center;
    padding: 18px;
    border-radius: 12px;
    margin-top: 35px;
    font-size: 12px;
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


def show_table(df, title="View data"):
    if df.empty:
        st.info("No data available.")
        return

    with st.expander(title):
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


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

    st.markdown(
        f'<div class="section-subtitle">{description}</div>',
        unsafe_allow_html=True
    )


def show_kpis(items):
    cols = st.columns(len(items))

    for i, (col, item) in enumerate(zip(cols, items)):
        label, value = item

        with col:
            st.markdown(
                f"""
                <div class="kpi-card kpi-{i % 5}">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


# =========================================================
# GLOBAL FILTER DATA
# =========================================================

daily_filter_data = load_csv("daily_sales.csv")
country_filter_data = load_csv("country_sales_performance.csv")
segment_filter_data = load_csv(
    "advanced_customer_segment_analysis.csv"
)

date_min = date_max = None

if not daily_filter_data.empty and "Date" in daily_filter_data.columns:
    parsed = pd.to_datetime(
        daily_filter_data["Date"],
        errors="coerce"
    ).dropna()

    if not parsed.empty:
        date_min = parsed.min().date()
        date_max = parsed.max().date()

country_options = ["All Countries"]

if "Country" in country_filter_data.columns:
    country_options += sorted(
        country_filter_data["Country"].dropna().astype(str).unique()
    )

segment_options = ["All Segments"]

if "Customer_Segment" in segment_filter_data.columns:
    segment_options += sorted(
        segment_filter_data["Customer_Segment"].dropna().astype(str).unique()
    )


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    # PRODUCT BRANDING
    st.markdown(
        """
        <div class="dp-brand">
            <div class="dp-brand-name">DataPulse</div>
            <div class="dp-brand-tag">BUSINESS INTELLIGENCE SUITE</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # NAVIGATION
    st.markdown(
        '<div class="dp-nav-label">WORKSPACE NAVIGATION</div>',
        unsafe_allow_html=True
    )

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
        ],
        label_visibility="collapsed"
    )

    st.divider()

    # GLOBAL FILTERS
    with st.expander("GLOBAL FILTERS", expanded=False):

        selected_dates = None

        if date_min and date_max:
            selected_dates = st.date_input(
                "Date Range",
                value=(date_min, date_max),
                min_value=date_min,
                max_value=date_max,
                key="global_date_range"
            )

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

    # PRODUCT FOOTER
    st.markdown(
        """
        <div class="dp-sidebar-footer">
            DATAPULSE ANALYTICS<br>
            Python &bull; SQL &bull; AI &bull; ML<br>
            Enterprise Intelligence Platform
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# FILTER ENGINE
# =========================================================

def apply_filters(df):

    if df.empty:
        return df

    result = df.copy()

    if (
        selected_country != "All Countries"
        and "Country" in result.columns
    ):
        result = result[
            result["Country"].astype(str) == selected_country
        ]

    if selected_segment != "All Segments":

        for col in ["Customer_Segment", "CLV_Segment"]:

            if col in result.columns:
                result = result[
                    result[col].astype(str) == selected_segment
                ]

    if (
        selected_dates
        and isinstance(selected_dates, (tuple, list))
        and len(selected_dates) == 2
    ):

        for col in ["Date", "InvoiceDate", "Month"]:

            if col in result.columns:

                parsed = pd.to_datetime(
                    result[col],
                    errors="coerce"
                )

                start = pd.Timestamp(selected_dates[0])
                end = (
                    pd.Timestamp(selected_dates[1])
                    + pd.Timedelta(days=1)
                )

                result = result[
                    parsed.ge(start) & parsed.lt(end)
                ]

                break

    return result


# =========================================================
# ADVANCED CHART ENGINE
# =========================================================


def show_chart(
    filename,
    x,
    y,
    title,
    chart_type="bar"
):

    df = apply_filters(load_csv(filename))

    if df.empty:
        st.info(f"No data available for {title}.")
        return

    if x not in df.columns or y not in df.columns:
        st.warning(f"Required columns unavailable for {title}.")
        return

    df = df.dropna(subset=[x, y]).copy()

    df[y] = pd.to_numeric(df[y], errors="coerce")
    df = df.dropna(subset=[y])

    if df.empty:
        st.info("No usable numeric records.")
        return

    # Category-specific colour identities
    identity = (filename + " " + title).lower()

    if any(word in identity for word in ["customer", "segment", "clv", "rfm"]):
        colors = ["#E49A16", "#9255A0", "#078568", "#D95745", "#C17C2F"]

    elif any(word in identity for word in ["product", "stock"]):
        colors = ["#9255A0", "#C17C2F", "#078568", "#E49A16", "#D95745"]

    elif any(word in identity for word in ["forecast", "predict"]):
        colors = ["#D95745", "#E49A16", "#078568", "#9255A0"]

    elif any(word in identity for word in ["regional", "country", "geographic"]):
        colors = ["#287F75", "#E49A16", "#9255A0", "#D95745"]

    elif any(word in identity for word in ["quality", "risk", "missing", "failed", "anomaly"]):
        colors = ["#D95745", "#E49A16", "#078568", "#9255A0"]

    else:
        colors = ["#078568", "#E49A16", "#D95745", "#9255A0", "#287F75"]

    if chart_type == "line":

        fig = px.line(
            df,
            x=x,
            y=y,
            markers=True,
            title=title,
            color_discrete_sequence=colors
        )

        fig.update_traces(
            line=dict(color=colors[0], width=3.5),
            marker=dict(size=8, color=colors[1])
        )

    elif chart_type == "pie":

        fig = px.pie(
            df,
            names=x,
            values=y,
            hole=0.58,
            title=title,
            color_discrete_sequence=colors
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(line=dict(color="white", width=2))
        )

    else:

        horizontal = (
            df[x].nunique() > 5
            or x in ["Description", "Country", "StockCode"]
        )

        if horizontal:

            fig = px.bar(
                df.sort_values(y),
                x=y,
                y=x,
                orientation="h",
                title=title,
                color=y,
                color_continuous_scale=colors[:3]
            )

        else:

            fig = px.bar(
                df,
                x=x,
                y=y,
                title=title,
                color=x,
                color_discrete_sequence=colors
            )

    fig.update_layout(
        template="plotly_white",
        font=dict(
            family="Inter",
            color="#263746",
            size=12
        ),
        title=dict(
            font=dict(size=17, color="#263746"),
            x=0.02
        ),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=20, r=20, t=65, b=25),
        height=390,
        showlegend=True,
        legend=dict(
            bgcolor="rgba(255,255,255,0)",
            font=dict(size=11)
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#EDF1EC",
        zeroline=False
    )

    fig.update_yaxes(
        showgrid=False,
        zeroline=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# MAIN HERO HEADER
# =========================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-tag">INTELLIGENCE • ANALYTICS • INNOVATION</div>
        <h1>DataPulse</h1>
        <p>
            Advanced AI-Powered Data Quality
            & Business Intelligence Platform
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================

# =========================================================
# 1. OVERVIEW ? EDITORIAL EXECUTIVE DASHBOARD
# =========================================================

if page == "Overview":

    hero_left, hero_right = st.columns([1.65, 1], gap="large")

    with hero_left:
        st.markdown(
            """
            <div style="padding:30px 25px;border-left:5px solid #075B46;
            background:rgba(7,91,70,0.045);border-radius:4px 16px 16px 4px;
            min-height:185px;">
                <div style="color:#B7791F;font-size:11px;font-weight:800;
                letter-spacing:2px;">DATAPULSE / EXECUTIVE BRIEFING</div>
                <h1 style="color:#075B46;font-size:34px;line-height:1.15;
                margin:15px 0 10px;">Business at a Glance.</h1>
                <p style="color:#718096;font-size:14px;line-height:1.8;">
                Transform retail data into meaningful business intelligence.
                Explore revenue, customers and operational performance.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with hero_right:
        kpi = load_csv("datapulse_final_kpi_summary.csv")
        st.markdown(
            """
            <div style="color:#B7791F;font-size:11px;font-weight:800;
            letter-spacing:2px;">EXECUTIVE SNAPSHOT</div>
            <h3 style="color:#075B46;margin:8px 0 14px;">
            Key Performance Indicators</h3>
            """,
            unsafe_allow_html=True
        )

        if not kpi.empty and {"Metric", "Value"}.issubset(kpi.columns):
            items = [
                (str(r["Metric"]), str(r["Value"]))
                for _, r in kpi.head(4).iterrows()
            ]
            show_kpis(items)
        else:
            st.info("KPI summary is not available.")

    st.divider()

    st.markdown(
        """
        <div style="margin-top:15px;margin-bottom:12px;">
            <span style="color:#B7791F;font-size:11px;font-weight:800;
            letter-spacing:2px;">FEATURED ANALYSIS / 01</span>
            <h2 style="color:#075B46;font-size:27px;margin:6px 0;">
            The Revenue Story</h2>
            <p style="color:#718096;font-size:13px;">
            Explore monthly sales movement and business growth.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    show_chart(
        "monthly_sales.csv",
        "Month",
        "Total Revenue",
        "Monthly Revenue Evolution",
        "line"
    )

    st.markdown(
        """
        <div style="margin-top:32px;margin-bottom:15px;">
            <span style="color:#B7791F;font-size:11px;font-weight:800;
            letter-spacing:2px;">BUSINESS INTELLIGENCE / 02</span>
            <h2 style="color:#075B46;font-size:25px;margin:6px 0;">
            Inside the Business</h2>
            <p style="color:#718096;font-size:13px;">
            Discover customer patterns and business opportunities.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    portfolio_col, intelligence_col = st.columns(
        [1.35, 1], gap="large"
    )

    with portfolio_col:
        st.markdown(
            """
            <span style="color:#174A83;font-size:11px;font-weight:800;
            letter-spacing:1.5px;">CUSTOMER LANDSCAPE</span>
            <h3 style="color:#075B46;margin:5px 0;">
            Portfolio Composition</h3>
            """,
            unsafe_allow_html=True
        )

        show_chart(
            "advanced_customer_segment_analysis.csv",
            "Customer_Segment",
            "Customer_Count",
            "Customer Segment Distribution",
            "pie"
        )

    with intelligence_col:
        st.markdown(
            """
            <span style="color:#174A83;font-size:11px;font-weight:800;
            letter-spacing:1.5px;">DECISION INTELLIGENCE</span>
            <h3 style="color:#075B46;margin:5px 0 15px;">
            Explore the Signals</h3>

            <div class="insight-panel">
                <h4>01 / Revenue Intelligence</h4>
                <p>Discover monthly sales movement and revenue patterns.</p>
            </div>
            <div class="insight-panel">
                <h4>02 / Customer Intelligence</h4>
                <p>Understand customer segments, loyalty and value.</p>
            </div>
            <div class="insight-panel">
                <h4>03 / Predictive Intelligence</h4>
                <p>Explore future revenue and business opportunities.</p>
            </div>
            <div class="insight-panel">
                <h4>04 / Data Intelligence</h4>
                <p>Monitor data quality and improve decision confidence.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown(
        """
        <div style="margin-top:20px;margin-bottom:15px;">
            <span style="color:#B7791F;font-size:11px;font-weight:800;
            letter-spacing:2px;">ANALYTICS COLLECTION / 03</span>
            <h2 style="color:#075B46;font-size:25px;margin:6px 0;">
            The DataPulse Showcase</h2>
            <p style="color:#718096;font-size:13px;">
            Explore the analytical outputs generated by DataPulse.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    gallery_left, gallery_right = st.columns(
        [1.3, 1], gap="large"
    )

    with gallery_left:
        st.markdown("**01 | Executive Analytics Dashboard**")
        load_image("datapulse_final_dashboard.png")

    with gallery_right:
        st.markdown("**02 | Customer Segmentation Analysis**")
        load_image("advanced_customer_segment_distribution.png")


elif page == "Sales Intelligence":

    section_header(
        "Sales Intelligence",
        "Analyse revenue trends, sales cycles and business growth."
    )

    monthly = apply_filters(load_csv("monthly_sales.csv"))
    daily = apply_filters(load_csv("daily_sales.csv"))
    yearly = apply_filters(load_csv("yearly_sales.csv"))

    monthly_total = (
        pd.to_numeric(
            monthly["Total Revenue"],
            errors="coerce"
        ).sum()
        if "Total Revenue" in monthly.columns else 0
    )

    show_kpis([
        ("Monthly Revenue", f"{monthly_total:,.2f}"),
        ("Daily Records", f"{len(daily):,}"),
        ("Yearly Records", f"{len(yearly):,}")
    ])

    st.markdown("### 📊 Sales Performance")

    show_chart(
        "monthly_sales.csv",
        "Month",
        "Total Revenue",
        "Monthly Revenue Trend",
        "line"
    )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "daily_sales.csv",
            "Date",
            "Daily_Revenue",
            "Daily Sales Performance",
            "line"
        )

    with c2:
        show_chart(
            "weekly_sales.csv",
            "Week",
            "Weekly_Revenue",
            "Weekly Sales Performance"
        )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "quarterly_sales.csv",
            "Quarter",
            "Revenue",
            "Quarterly Revenue"
        )

    with c2:
        show_chart(
            "yearly_sales.csv",
            "Year",
            "Revenue",
            "Annual Revenue"
        )

    st.markdown("### 🕒 Sales Behaviour")

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "weekday_sales.csv",
            "Day",
            "Revenue",
            "Weekday Sales"
        )

    with c2:
        show_chart(
            "hourly_sales.csv",
            "Hour",
            "Revenue",
            "Hourly Sales"
        )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "seasonal_sales.csv",
            "Season",
            "Revenue",
            "Seasonal Revenue"
        )

    with c2:
        load_image("monthly_sales_growth_trend.png")
        load_image("quarterly_sales_chart.png")

    st.markdown("### Existing Sales Reports")

    c1, c2 = st.columns(2)

    with c1:
        load_image("monthly_sales_chart.png")
        load_image("daily_sales.png")

    with c2:
        load_image("weekly_sales.png")
        load_image("hourly_sales_chart.png")

    show_table(monthly, "Monthly sales data")
    show_download(monthly, "monthly_sales.csv")


# =========================================================
# 3. CUSTOMER INTELLIGENCE
# =========================================================

elif page == "Customer Intelligence":

    section_header(
        "Customer Intelligence",
        "Discover customer value, loyalty, retention and behaviour."
    )

    rfm = apply_filters(
        load_csv("customer_rfm_segment_summary.csv")
    )

    clv = apply_filters(
        load_csv("customer_clv_segment_summary.csv")
    )

    marketing = apply_filters(
        load_csv("customer_marketing_segment_summary.csv")
    )

    customer_count = (
        int(pd.to_numeric(
            rfm["Customer_Count"],
            errors="coerce"
        ).sum())
        if "Customer_Count" in rfm.columns else 0
    )

    avg_clv = (
        pd.to_numeric(
            clv["Average_CLV"],
            errors="coerce"
        ).mean()
        if "Average_CLV" in clv.columns else 0
    )

    show_kpis([
        ("RFM Customers", f"{customer_count:,}"),
        ("Average CLV", f"{avg_clv:,.2f}"),
        ("Customer Segments", f"{len(rfm):,}")
    ])

    st.markdown("### 👥 Customer Portfolio")

    c1, c2 = st.columns([1.3, 1])

    with c1:
        show_chart(
            "customer_rfm_segment_summary.csv",
            "Customer_Segment",
            "Customer_Count",
            "Customer Segmentation"
        )

    with c2:
        show_chart(
            "customer_clv_segment_summary.csv",
            "CLV_Segment",
            "Customer_Count",
            "Lifetime Value Distribution",
            "pie"
        )

    st.markdown("### 💎 Customer Value")

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "customer_clv_segment_summary.csv",
            "CLV_Segment",
            "Average_CLV",
            "Customer Lifetime Value"
        )

    with c2:
        show_chart(
            "customer_marketing_segment_summary.csv",
            "Customer_Segment",
            "Customer_Count",
            "Marketing Segments"
        )

    st.markdown("### 🔄 Retention & Behaviour")

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "repeat_customer_summary.csv",
            "Customer_Type",
            "Customer_Count",
            "Repeat Customer Analysis",
            "pie"
        )

    with c2:
        show_chart(
            "customer_average_order_value.csv",
            "CustomerID",
            "Average_Order_Value",
            "Customer Average Order Value"
        )

    st.markdown("### Existing Customer Reports")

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
        "Explore product demand, sales performance and profitability."
    )

    products = apply_filters(
        load_csv("top_10_products_by_revenue.csv")
    )

    demand = apply_filters(
        load_csv("product_demand_analysis.csv")
    )

    profit = apply_filters(
        load_csv("product_profitability_analysis.csv")
    )

    top_revenue = (
        pd.to_numeric(
            products["Revenue"],
            errors="coerce"
        ).sum()
        if "Revenue" in products.columns else 0
    )

    product_count = (
        demand["StockCode"].nunique()
        if "StockCode" in demand.columns else len(demand)
    )

    total_profit = (
        pd.to_numeric(
            profit["Estimated_Profit"],
            errors="coerce"
        ).sum()
        if "Estimated_Profit" in profit.columns else 0
    )

    show_kpis([
        ("Top Product Revenue", f"{top_revenue:,.2f}"),
        ("Products Analysed", f"{product_count:,}"),
        ("Estimated Profit", f"{total_profit:,.2f}")
    ])

    st.markdown("### 🏆 Product Rankings")

    show_chart(
        "top_10_products_by_revenue.csv",
        "Description",
        "Revenue",
        "Top Products by Revenue"
    )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "top_10_products_by_quantity.csv",
            "Description",
            "Total_Quantity_Sold",
            "Top Products by Quantity"
        )

    with c2:
        show_chart(
            "product_profitability_analysis.csv",
            "Description",
            "Estimated_Profit",
            "Product Profitability"
        )

    st.markdown("### 📦 Demand & Returns")

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "product_demand_analysis.csv",
            "Description",
            "Total_Quantity_Sold",
            "Product Demand"
        )

    with c2:
        show_chart(
            "top_10_cancelled_products.csv",
            "Description",
            "Cancelled_Quantity",
            "Cancelled Product Ranking"
        )

    show_chart(
        "cancellation_return_comparison.csv",
        "Category",
        "Quantity",
        "Cancellation & Return Analysis",
        "pie"
    )

    st.markdown("### Existing Product Reports")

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
        "Forecast future sales and evaluate machine learning models."
    )

    forecast = apply_filters(
        load_csv("next_3_months_sales_forecast.csv")
    )

    comparison = load_csv("forecast_model_comparison.csv")

    forecast_total = (
        pd.to_numeric(
            forecast["Predicted_Revenue"],
            errors="coerce"
        ).sum()
        if "Predicted_Revenue" in forecast.columns else 0
    )

    best_model = "N/A"

    if not comparison.empty and {"Model", "MAE"}.issubset(comparison.columns):

        temp = comparison.copy()

        temp["MAE"] = pd.to_numeric(
            temp["MAE"],
            errors="coerce"
        )

        temp = temp.dropna(subset=["MAE"])

        if not temp.empty:
            best_model = str(
                temp.loc[temp["MAE"].idxmin(), "Model"]
            )

    show_kpis([
        ("Forecast Periods", f"{len(forecast):,}"),
        ("Forecast Revenue", f"{forecast_total:,.2f}"),
        ("Best MAE Model", best_model)
    ])

    st.markdown("### 🔮 Revenue Forecast")

    show_chart(
        "next_3_months_sales_forecast.csv",
        "Month",
        "Predicted_Revenue",
        "Future Revenue Projection",
        "line"
    )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            "advanced_sales_forecast.csv",
            "Month",
            "Predicted_Revenue",
            "Advanced Sales Forecast",
            "line"
        )

    with c2:
        show_chart(
            "forecast_model_comparison.csv",
            "Model",
            "MAE",
            "Model Accuracy - MAE"
        )

    st.markdown("### 🧠 Machine Learning Evaluation")

    show_chart(
        "forecast_model_comparison.csv",
        "Model",
        "RMSE",
        "Model Evaluation - RMSE"
    )

    predictions = load_csv("forecast_model_predictions.csv")

    if not predictions.empty and "Month" in predictions.columns:

        value_cols = [
            c for c in predictions.columns if c != "Month"
        ]

        melted = predictions.melt(
            id_vars="Month",
            value_vars=value_cols,
            var_name="Model",
            value_name="Revenue"
        )

        melted["Revenue"] = pd.to_numeric(
            melted["Revenue"],
            errors="coerce"
        )

        fig = px.line(
            melted,
            x="Month",
            y="Revenue",
            color="Model",
            markers=True,
            title="Actual vs Predicted Revenue",
            color_discrete_sequence=PALETTE
        )

        fig.update_layout(
            template="plotly_white",
            height=440,
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(color=TEXT)
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Prediction comparison data is not available.")

    st.markdown("### Existing Forecast Reports")

    c1, c2 = st.columns(2)

    with c1:
        load_image("sales_forecasting_dashboard.png")
        load_image("sales_forecast_trend.png")
        load_image("forecast_model_mae_comparison.png")

    with c2:
        load_image("forecast_model_prediction_comparison.png")
        load_image("forecast_model_rmse_comparison.png")
        load_image("advanced_forecast_accuracy.png")

    show_table(comparison, "Forecast model comparison")
    show_table(forecast, "Future sales forecast")


# =========================================================
# 6. REGIONAL INSIGHTS
# =========================================================

elif page == "Regional Insights":

    section_header(
        "Regional Intelligence",
        "Explore global sales distribution and geographic performance."
    )

    regional = apply_filters(
        load_csv("regional_sales_insights.csv")
    )

    countries = apply_filters(
        load_csv("country_sales_performance.csv")
    )

    region_revenue = (
        pd.to_numeric(
            regional["Total_Revenue"],
            errors="coerce"
        ).sum()
        if "Total_Revenue" in regional.columns else 0
    )

    country_count = (
        countries["Country"].nunique()
        if "Country" in countries.columns else 0
    )

    region_count = (
        regional["Region"].nunique()
        if "Region" in regional.columns else 0
    )

    show_kpis([
        ("Regional Revenue", f"{region_revenue:,.2f}"),
        ("Countries", f"{country_count:,}"),
        ("Regions", f"{region_count:,}")
    ])

    st.markdown("### 🌍 Regional Performance")

    c1, c2 = st.columns([1.3, 1])

    with c1:
        show_chart(
            "regional_sales_insights.csv",
            "Region",
            "Total_Revenue",
            "Revenue by Region"
        )

    with c2:
        show_chart(
            "regional_sales_insights.csv",
            "Region",
            "Total_Quantity",
            "Quantity Distribution",
            "pie"
        )

    st.markdown("### 🏅 Country Rankings")

    show_chart(
        "top_10_countries_by_revenue.csv",
        "Country",
        "Total_Revenue",
        "Top 10 Countries by Revenue"
    )

    show_chart(
        "bottom_10_countries_by_revenue.csv",
        "Country",
        "Total_Revenue",
        "Bottom 10 Countries by Revenue"
    )

    st.markdown("### 📈 Country Monthly Performance")

    country_month = load_csv("country_month_sales.csv")

    if (
        not country_month.empty
        and {"Country", "Month", "Revenue"}.issubset(
            country_month.columns
        )
    ):

        options = sorted(
            country_month["Country"].dropna().astype(str).unique()
        )

        if selected_country != "All Countries" and selected_country in options:
            default_index = options.index(selected_country)
        else:
            default_index = 0

        if options:

            chosen = st.selectbox(
                "Select country",
                options,
                index=default_index,
                key="regional_monthly_country"
            )

            filtered = country_month[
                country_month["Country"].astype(str) == chosen
            ]

            fig = px.area(
                filtered,
                x="Month",
                y="Revenue",
                title=f"Monthly Revenue - {chosen}",
                color_discrete_sequence=[PLUM]
            )

            fig.update_layout(
                template="plotly_white",
                height=390,
                paper_bgcolor="white",
                plot_bgcolor="white"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Country-month sales data is not available.")

    st.markdown("### Existing Regional Reports")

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
        "Data Quality Command Centre",
        "Monitor completeness, validation and data improvement."
    )

    quality = load_csv("data_quality_report.csv")
    validation = load_csv("business_validation_report.csv")
    improvement = load_csv("data_improvement_report.csv")
    eda = load_csv("eda_summary_report.csv")

    missing_total = (
        pd.to_numeric(
            quality["Missing Values"],
            errors="coerce"
        ).sum()
        if "Missing Values" in quality.columns else 0
    )

    failed_total = (
        pd.to_numeric(
            validation["Failed Records"],
            errors="coerce"
        ).sum()
        if "Failed Records" in validation.columns else 0
    )

    show_kpis([
        ("Columns Profiled", f"{len(quality):,}"),
        ("Missing Values", f"{missing_total:,.0f}"),
        ("Validation Failures", f"{failed_total:,.0f}")
    ])

    st.markdown("### 🔍 Quality Monitoring")

    c1, c2 = st.columns(2)

    with c1:
        show_table(quality, "Data quality profile")

    with c2:
        show_table(validation, "Business validation report")

    st.markdown("### 🛠 Data Improvement")

    show_table(
        improvement,
        "Before and after improvement"
    )

    st.markdown("### 📊 Exploratory Analysis")

    show_table(
        eda,
        "Exploratory data analysis summary"
    )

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
        "Report Library",
        "Explore, preview and download your DataPulse project outputs."
    )

    csv_files = sorted(REPORTS_DIR.glob("*.csv"))
    image_files = sorted(REPORTS_DIR.glob("*.png"))

    other_files = sorted(
        f for f in REPORTS_DIR.iterdir()
        if f.is_file()
        and f.suffix.lower() in [".html", ".md"]
    )

    show_kpis([
        ("CSV Reports", f"{len(csv_files):,}"),
        ("Visual Reports", f"{len(image_files):,}"),
        ("Documentation", f"{len(other_files):,}")
    ])

    st.markdown("### 📁 CSV Data Library")

    for file in csv_files:

        df = load_csv(file.name)

        with st.expander(f"📄 {file.name}"):

            if not df.empty:

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    f"Download {file.name}",
                    data=df.to_csv(index=False).encode("utf-8"),
                    file_name=file.name,
                    mime="text/csv",
                    key=f"all_csv_{file.name}"
                )

            else:
                st.info("This CSV is empty or could not be read.")

    st.markdown("### 🖼 Visual Report Gallery")

    for file in image_files:

        with st.expander(f"📊 {file.name}"):

            st.image(
                str(file),
                use_container_width=True
            )

    st.markdown("### 📚 Project Documentation")

    for file in other_files:

        with st.expander(f"📘 {file.name}"):

            if file.suffix.lower() == ".md":

                try:
                    st.markdown(
                        file.read_text(encoding="utf-8")
                    )

                except Exception:
                    st.info("Could not preview this report.")

            else:

                st.caption(
                    "HTML report is available in your reports folder."
                )

                st.code(str(file))


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        DATAPULSE | ADVANCED AI-POWERED DATA QUALITY
        & BUSINESS INTELLIGENCE PLATFORM
        <br><br>
        Built with Python • Streamlit • Pandas • Plotly
    </div>
    """,
    unsafe_allow_html=True
)