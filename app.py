import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Superstore Sales Dashboard")
st.markdown("Interactive Business Intelligence Dashboard built using Streamlit")

# Load Data
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Sidebar Filters
st.sidebar.header("Filter Data")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

st.markdown("---")

# Sales by Category
sales_by_category = filtered_df.groupby("Category")["Sales"].sum().reset_index()

fig1 = px.bar(
    sales_by_category,
    x="Category",
    y="Sales",
    title="Sales by Category"
)

st.plotly_chart(fig1, use_container_width=True)

# Sales by Region
sales_by_region = filtered_df.groupby("Region")["Sales"].sum().reset_index()

fig2 = px.pie(
    sales_by_region,
    names="Region",
    values="Sales",
    title="Sales by Region"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly Sales Trend
monthly_sales = filtered_df.groupby(
    filtered_df["Order Date"].dt.to_period("M")
)["Sales"].sum().reset_index()

monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

fig3 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    title="Monthly Sales Trend"
)

st.plotly_chart(fig3, use_container_width=True)
# Top 10 Products by Sales
top_products = filtered_df.groupby("Product Name")["Sales"].sum().reset_index()
top_products = top_products.sort_values(by="Sales", ascending=False).head(10)

fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales"
)

st.plotly_chart(fig4, use_container_width=True)
profit_sub = filtered_df.groupby("Sub-Category")["Profit"].sum().reset_index()

fig5 = px.bar(
    profit_sub,
    x="Sub-Category",
    y="Profit",
    title="Profit by Sub-Category"
)

st.plotly_chart(fig5, use_container_width=True)