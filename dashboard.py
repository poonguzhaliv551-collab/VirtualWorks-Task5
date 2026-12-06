
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Interactive Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Executive Dashboard")
st.write("Business Performance Analysis and Decision Support")
st.caption("Demo dashboard using automatically generated sample business data.")

# Generate sample business dataset
months = pd.date_range("2026-01-01", periods=12, freq="MS")

regions = ["North", "South", "East", "West"]

departments = [
    "Marketing",
    "Sales",
    "Finance",
    "HR",
    "Operations"
]

records = []

for month_index, month in enumerate(months):
    for region_index, region in enumerate(regions):
        for dept_index, department in enumerate(departments):

            revenue = (
                25000
                + month_index * 1800
                + region_index * 3500
                + dept_index * 2200
            )

            expenses = revenue * (
                0.55 + (dept_index * 0.025)
            )

            profit = revenue - expenses

            customers = (
                100
                + month_index * 8
                + region_index * 15
                + dept_index * 10
            )

            records.append({
                "Date": month,
                "Region": region,
                "Department": department,
                "Revenue": round(revenue, 2),
                "Expenses": round(expenses, 2),
                "Profit": round(profit, 2),
                "Customers": customers
            })

df = pd.DataFrame(records)

# Sidebar filters
st.sidebar.title("Dashboard Filters")

selected_regions = st.sidebar.multiselect(
    "Select Regions",
    regions,
    default=regions
)

selected_departments = st.sidebar.multiselect(
    "Select Departments",
    departments,
    default=departments
)

selected_months = st.sidebar.multiselect(
    "Select Months",
    options=sorted(df["Date"].dt.strftime("%B").unique()),
    default=sorted(df["Date"].dt.strftime("%B").unique())
)

# Filter dataset
filtered_df = df[
    (df["Region"].isin(selected_regions))
    & (df["Department"].isin(selected_departments))
    & (df["Date"].dt.strftime("%B").isin(selected_months))
]

if filtered_df.empty:
    st.warning("No data available. Please change the filters.")
    st.stop()

# KPI calculations
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_customers = filtered_df["Customers"].sum()
total_expenses = filtered_df["Expenses"].sum()

profit_margin = 0

if total_revenue > 0:
    profit_margin = (total_profit / total_revenue) * 100

# KPI dashboard
st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"${total_revenue:,.0f}"
)

col2.metric(
    "Total Profit",
    f"${total_profit:,.0f}"
)

col3.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.divider()

# Trends over time
st.subheader("📈 Trends Over Time")

monthly_data = filtered_df.groupby(
    "Date", as_index=False
).agg({
    "Revenue": "sum",
    "Profit": "sum",
    "Expenses": "sum"
})

trend_fig = px.line(
    monthly_data,
    x="Date",
    y=["Revenue", "Profit", "Expenses"],
    markers=True,
    title="Monthly Business Performance"
)

st.plotly_chart(
    trend_fig,
    use_container_width=True
)

# Regional performance
st.subheader("🌍 Regional Performance")

regional_data = filtered_df.groupby(
    "Region", as_index=False
).agg({
    "Revenue": "sum",
    "Profit": "sum"
})

regional_fig = px.bar(
    regional_data,
    x="Region",
    y="Revenue",
    color="Profit",
    title="Revenue by Region",
    text_auto=True
)

st.plotly_chart(
    regional_fig,
    use_container_width=True
)

# Department analysis
st.subheader("🏢 Department Performance")

department_data = filtered_df.groupby(
    "Department", as_index=False
).agg({
    "Revenue": "sum",
    "Profit": "sum",
    "Expenses": "sum"
})

dept_fig = px.bar(
    department_data,
    x="Department",
    y=["Revenue", "Profit", "Expenses"],
    barmode="group",
    title="Department-wise Performance"
)

st.plotly_chart(
    dept_fig,
    use_container_width=True
)

# Revenue distribution
st.subheader("📊 Revenue Distribution")

pie_fig = px.pie(
    department_data,
    names="Department",
    values="Revenue",
    hole=0.4,
    title="Department Revenue Share"
)

st.plotly_chart(
    pie_fig,
    use_container_width=True
)

# Business insights
st.subheader("💡 Actionable Business Insights")

top_region = regional_data.loc[
    regional_data["Revenue"].idxmax()
]

top_department = department_data.loc[
    department_data["Profit"].idxmax()
]

st.success(
    f"Top performing region: {top_region['Region']} "
    f"with revenue of ${top_region['Revenue']:,.0f}"
)

st.info(
    f"Most profitable department: {top_department['Department']} "
    f"with profit of ${top_department['Profit']:,.0f}"
)

st.write(
    f"Total business expenses: ${total_expenses:,.0f}"
)

# Complete dataset
st.subheader("📋 Business Performance Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Download report
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Business Report",
    data=csv_data,
    file_name="business_performance_report.csv",
    mime="text/csv"
)

st.success("Interactive Executive Dashboard Generated Successfully!")

st.caption(
    "Developed using Python, Pandas, Plotly and Streamlit."
)
