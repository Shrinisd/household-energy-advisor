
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

from billing import (
    calculate_bill,
    calculate_what_if
)

from ai_advisor import analyze_energy_usage


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Household Energy Advisor",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Household Energy Advisor")
st.caption(
    "Monitor electricity consumption, estimate bills "
    "and receive AI-powered energy recommendations."
)


# ---------------------------------
# DATA UPLOAD
# ---------------------------------

st.sidebar.header("📂 Energy Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload electricity CSV",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
        st.sidebar.success("Uploaded dataset loaded!")

    else:
        df = load_data("data/energy_usage.csv")
        st.sidebar.info("Using sample dataset.")

except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# ---------------------------------
# ENERGY ANALYSIS
# ---------------------------------

summary = calculate_summary(df)

daily_usage = calculate_daily_usage(df)
weekly_usage = calculate_weekly_usage(df)
monthly_usage = calculate_monthly_usage(df)

peak_usage = find_peak_days(df)

total_units = summary["total_usage"]
average_usage = summary["average_daily_usage"]
peak_day = summary["maximum_daily_usage"]

estimated_bill = calculate_bill(total_units)


# ---------------------------------
# DASHBOARD METRICS
# ---------------------------------

st.subheader("📊 Energy Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Consumption",
    f"{total_units:.2f} kWh"
)

col2.metric(
    "Average Daily Usage",
    f"{average_usage:.2f} kWh"
)

col3.metric(
    "Highest Daily Usage",
    f"{peak_day:.2f} kWh"
)

col4.metric(
    "Estimated Bill",
    f"₹{estimated_bill:,.2f}"
)

st.caption(
    "Bill uses illustrative progressive tariff rates, "
    "not official electricity tariffs."
)


# ---------------------------------
# CONSUMPTION CHARTS
# ---------------------------------

st.divider()

st.subheader("📈 Electricity Consumption")

chart_type = st.selectbox(
    "Select consumption period",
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
    y_label="Electricity (kWh)"
)


# ---------------------------------
# PEAK USAGE ANALYSIS
# ---------------------------------

st.divider()

st.subheader("🔥 Highest Consumption Days")

st.dataframe(
    peak_usage,
    use_container_width=True,
    hide_index=True
)


# ---------------------------------
# BILLING AND WHAT-IF ANALYSIS
# ---------------------------------

st.divider()

st.subheader("💰 Electricity Bill & Savings Simulator")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Current Estimated Bill",
        f"₹{estimated_bill:,.2f}"
    )

with col2:
    reduction = st.slider(
        "Expected consumption reduction (%)",
        min_value=0,
        max_value=50,
        value=10
    )

result = calculate_what_if(
    total_units,
    reduction
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Reduced Consumption",
    f"{result['reduced_units']:.2f} kWh"
)

col2.metric(
    "New Estimated Bill",
    f"₹{result['reduced_bill']:,.2f}"
)

col3.metric(
    "Potential Savings",
    f"₹{result['estimated_savings']:,.2f}"
)


# ---------------------------------
# AI ENERGY ADVISOR
# ---------------------------------

st.divider()

st.subheader("🤖 AI Energy Advisor")

st.write(
    "Generate personalized recommendations "
    "using your household electricity data."
)

if st.button(
    "Generate AI Recommendations",
    type="primary"
):

    with st.spinner(
        "AI is analysing your electricity consumption..."
    ):

        try:
            recommendations = analyze_energy_usage(
                summary,
                daily_usage,
                peak_usage
            )

            st.markdown(recommendations)

        except Exception as e:
            st.error(
                f"Unable to generate recommendations: {e}"
            )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "Household Energy Advisor | "
    "AI-powered electricity monitoring and optimization"
)
    