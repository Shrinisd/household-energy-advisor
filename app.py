
import streamlit as st
import pandas as pd

from analysis import (
    load_data,
    calculate_summary,
    calculate_daily_usage,
    calculate_weekly_usage,
    calculate_monthly_usage,
    find_peak_days
)

from billing import calculate_bill, calculate_what_if
from ai_advisor import analyze_energy_usage


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Household Energy Advisor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================
# CUSTOM DASHBOARD STYLING
# =========================================

st.markdown("""
<style>

/* =================================
   REMOVE TOP WHITE SPACE
================================= */

/* Match Streamlit header with dashboard */
[data-testid="stHeader"] {
    background-color: #0b1120 !important;
}

/* Hide decorative toolbar background */
[data-testid="stToolbar"] {
    background-color: #0b1120 !important;
}

/* Remove excess top padding */
.block-container {
    padding-top: 1rem !important;
    padding-bottom: 3rem !important;
}

/* Main application background */
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

/* =================================
   GLOBAL TEXT
================================= */

.stApp p,
.stApp li,
.stApp label,
.stApp small {
    color: #e2e8f0 !important;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #ffffff !important;
}

[data-testid="stCaptionContainer"] p {
    color: #b8c7d9 !important;
}

/* =================================
   SIDEBAR
================================= */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #1b3453 0%,
        #101c30 100%
    );
    border-right: 1px solid #3b5575;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #ffffff !important;
}

/* =================================
   CSV UPLOADER
================================= */

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background-color: #203b5c !important;
    border: 1px solid #6485aa !important;
    border-radius: 12px;
    padding: 14px;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background-color: #203b5c !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
    background-color: #2563eb !important;
    border: 1px solid #60a5fa !important;
    border-radius: 7px;
}

/* =================================
   DATASET STATUS BOX
================================= */

.dataset-status {
    background: #163b5c;
    border: 1px solid #38bdf8;
    border-left: 5px solid #38bdf8;
    border-radius: 10px;
    padding: 13px 12px;
    margin-top: 12px;
    margin-bottom: 12px;
    color: #ffffff !important;
    font-size: 14px;
    font-weight: 600;
    line-height: 1.5;
}

.dataset-status span {
    color: #ffffff !important;
}

.dataset-success {
    background: #164534;
    border: 1px solid #4ade80;
    border-left: 5px solid #4ade80;
    border-radius: 10px;
    padding: 13px 12px;
    margin-top: 12px;
    margin-bottom: 12px;
    color: #ffffff !important;
    font-size: 14px;
    font-weight: 600;
}

/* =================================
   METRIC CARDS
================================= */

[data-testid="stMetric"] {
    background-color: #17243a;
    border: 1px solid #344b69;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #d1dbea !important;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

[data-testid="stMetricDelta"] {
    color: #86efac !important;
}

/* =================================
   DROPDOWNS
================================= */

[data-baseweb="select"] > div {
    background-color: #17243a !important;
    border-color: #456486 !important;
}

[data-baseweb="select"] * {
    color: #ffffff !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #17243a !important;
}

[data-baseweb="menu"] li {
    color: #ffffff !important;
}

/* =================================
   SLIDERS
================================= */

[data-testid="stSlider"] label,
[data-testid="stSlider"] p {
    color: #ffffff !important;
}

/* =================================
   INPUT FIELDS
================================= */

[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background-color: #17243a !important;
    color: #ffffff !important;
}

/* =================================
   BUTTONS
================================= */

div.stButton > button {
    background-color: #0284c7;
    color: #ffffff !important;
    border: none;
    border-radius: 9px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #0369a1;
}

/* =================================
   TABLES
================================= */

[data-testid="stDataFrame"] {
    border: 1px solid #344b69;
    border-radius: 10px;
}

/* =================================
   ALERTS
================================= */

[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stAlert"] p {
    color: #ffffff !important;
}

/* =================================
   EXPANDERS
================================= */

[data-testid="stExpander"] {
    background-color: #17243a;
    border: 1px solid #344b69;
    border-radius: 10px;
}

/* =================================
   DIVIDERS
================================= */

hr {
    border-color: #344b69 !important;
}

/* =================================
   LINKS
================================= */

.stApp a {
    color: #38bdf8 !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# HEADER
# =========================================

st.title("⚡ Household Energy Advisor")

st.caption("SMART ENERGY MONITORING  |  AI-POWERED INSIGHTS")

st.markdown(
    "Understand your electricity consumption, "
    "estimate your energy bill, and discover ways to save."
)


# =========================================
# DATA UPLOAD
# =========================================

st.sidebar.title("⚙️ Dashboard Settings")
st.sidebar.subheader("Energy Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload electricity CSV",
    type=["csv"],
    help="Upload a CSV containing your household electricity usage."
)

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)

        st.sidebar.markdown("""
        <div class="dataset-success">
            ✓ Dataset uploaded successfully!
        </div>
        """, unsafe_allow_html=True)

    else:
        df = load_data("data/energy_usage.csv")

        st.sidebar.markdown("""
        <div class="dataset-status">
            <span>📂 Currently using sample dataset.</span>
        </div>
        """, unsafe_allow_html=True)

except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# =========================================
# DATA ANALYSIS
# =========================================

summary = calculate_summary(df)

daily_usage = calculate_daily_usage(df)
weekly_usage = calculate_weekly_usage(df)
monthly_usage = calculate_monthly_usage(df)

peak_usage = find_peak_days(df)

total_units = summary["total_usage"]
average_usage = summary["average_daily_usage"]
peak_day = summary["maximum_daily_usage"]

estimated_bill = calculate_bill(total_units)


# =========================================
# ENERGY OVERVIEW
# =========================================

st.divider()
st.subheader("📊 Energy Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Consumption", f"{total_units:.2f} kWh")
col2.metric("Daily Average", f"{average_usage:.2f} kWh")
col3.metric("Highest Daily Usage", f"{peak_day:.2f} kWh")
col4.metric("Estimated Bill", f"₹{estimated_bill:,.2f}")

st.caption(
    "⚠️ Estimated bill uses illustrative progressive tariff rates, "
    "not official electricity tariffs."
)


# =========================================
# CONSUMPTION ANALYTICS
# =========================================

st.divider()
st.subheader("📈 Consumption Analytics")

chart_type = st.selectbox(
    "Choose analysis period",
    ["Daily", "Weekly", "Monthly"]
)

if chart_type == "Daily":
    chart_data = daily_usage.set_index("date")
elif chart_type == "Weekly":
    chart_data = weekly_usage.set_index("date")
else:
    chart_data = monthly_usage.set_index("date")

st.line_chart(
    chart_data["kwh_used"],
    x_label="Date",
    y_label="Electricity Consumption (kWh)",
    color="#38bdf8"
)


# =========================================
# PEAK CONSUMPTION ANALYSIS
# =========================================

st.divider()
st.subheader("🔥 Peak Consumption Analysis")

st.write(
    "These are the five highest recorded consumption entries "
    "in the uploaded dataset."
)

st.dataframe(
    peak_usage,
    use_container_width=True,
    hide_index=True
)


# =========================================
# BILL AND SAVINGS SIMULATOR
# =========================================

st.divider()
st.subheader("💰 Bill Estimator & Savings Simulator")

bill_col, savings_col = st.columns(2)

with bill_col:
    st.markdown("#### Current Estimated Bill")

    st.metric(
        "Estimated Amount",
        f"₹{estimated_bill:,.2f}"
    )

    st.caption(
        f"Based on {total_units:.2f} kWh consumption"
    )

with savings_col:
    st.markdown("#### Explore Potential Savings")

    reduction = st.slider(
        "Reduce electricity consumption by",
        min_value=0,
        max_value=50,
        value=10,
        step=5,
        format="%d%%"
    )

result = calculate_what_if(total_units, reduction)

st.markdown("#### Your Savings Projection")

col1, col2, col3 = st.columns(3)

col1.metric("Reduced Consumption", f"{result['reduced_units']:.2f} kWh")
col2.metric("Projected Bill", f"₹{result['reduced_bill']:,.2f}")
col3.metric("Potential Savings", f"₹{result['estimated_savings']:,.2f}")


# =========================================
# AI ENERGY ADVISOR
# =========================================

st.divider()
st.subheader("🤖 AI Energy Advisor")

st.write(
    "Get practical recommendations based on your household's "
    "actual electricity consumption patterns."
)

if st.button("✨ Generate AI Recommendations", type="primary"):

    with st.spinner("Analysing your energy consumption..."):

        try:
            recommendations = analyze_energy_usage(
                summary,
                daily_usage,
                peak_usage
            )

            st.success("Analysis completed!")

            with st.container(border=True):
                st.markdown(recommendations)

        except Exception as e:
            st.error(
                f"Unable to generate recommendations: {e}"
            )


# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "⚡ Household Energy Advisor | "
    "Intelligent Energy Monitoring & Optimization"
)
