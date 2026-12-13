import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="E-commerce Sales Dashboard", page_icon="📊", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "processed" / "ecommerce_sales_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["Order Date", "Ship Date"])
    for col in ["Sales", "Profit", "Discount"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    return df

df = load_data()

st.title("📊 E-commerce Sales Analysis Dashboard")
st.caption("Explore sales, profit, orders, products, customers and regional performance.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)

categories = sorted(df["Category"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect("Category", categories, default=categories)
regions = sorted(df["Region"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
segments = sorted(df["Segment"].dropna().unique().tolist())
selected_segments = st.sidebar.multiselect("Customer segment", segments, default=segments)

filtered = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[filtered["Order Date"].dt.date.between(start_date, end_date)]
filtered = filtered[
    filtered["Category"].isin(selected_categories)
    & filtered["Region"].isin(selected_regions)
    & filtered["Segment"].isin(selected_segments)
]

if filtered.empty:
    st.warning("No records match the selected filters. Please adjust the filters.")
    st.stop()

# KPI cards
total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Order ID"].nunique()
total_quantity = filtered["Quantity"].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${total_sales:,.2f}")
c2.metric("Total Profit", f"${total_profit:,.2f}")
c3.metric("Total Orders", f"{total_orders:,}")
c4.metric("Units Sold", f"{total_quantity:,.0f}")

st.divider()

left, right = st.columns(2)
with left:
    st.subheader("Sales by Category")
    sales_cat = filtered.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig = px.bar(sales_cat, x="Category", y="Sales", color="Category",
                 title="Sales across product categories")
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Profit by Region")
    profit_region = filtered.groupby("Region", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    fig = px.bar(profit_region, x="Region", y="Profit", color="Region",
                 title="Profit across regions")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Monthly Sales Trend")
    monthly = (filtered.set_index("Order Date").resample("MS")["Sales"].sum()
               .reset_index().rename(columns={"Order Date": "Month"}))
    fig = px.line(monthly, x="Month", y="Sales", markers=True, title="Sales over time")
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Top 10 Products by Sales")
    top_products = (filtered.groupby("Product Name", as_index=False)["Sales"].sum()
                    .nlargest(10, "Sales").sort_values("Sales"))
    fig = px.bar(top_products, x="Sales", y="Product Name", orientation="h",
                 title="Top products")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Sales by Sub-Category")
subcat = filtered.groupby("Sub-Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
fig = px.bar(subcat, x="Sub-Category", y="Sales", title="Sub-category sales")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Filtered Data")
st.dataframe(filtered, use_container_width=True, hide_index=True)
st.download_button(
    "Download filtered data (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8-sig"),
    file_name="ecommerce_sales_filtered.csv",
    mime="text/csv"
)
