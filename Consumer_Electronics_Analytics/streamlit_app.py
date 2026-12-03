
import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

# Page settings
st.set_page_config(
    page_title="Electronics Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Connect to Snowflake
session = get_active_session()

# Load cleaned dataset
df = session.table(
    "RETAIL_SALES_DB.ANALYTICS.CLEAN_ELECTRONICS_DATA"
).to_pandas()

# Dashboard title
st.title("📊 Consumer Electronics Analytics Dashboard")
st.write("Analysis of customer purchase behaviour and satisfaction")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

categories = sorted(df["PRODUCTCATEGORY"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select Product Categories",
    categories,
    default=categories
)

brands = sorted(df["PRODUCTBRAND"].dropna().unique())
selected_brands = st.sidebar.multiselect(
    "Select Product Brands",
    brands,
    default=brands
)

filtered_df = df[
    (df["PRODUCTCATEGORY"].isin(selected_categories)) &
    (df["PRODUCTBRAND"].isin(selected_brands))
]

# Key metrics
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", f"{len(filtered_df):,}")
col2.metric(
    "Average Product Price",
    f"{filtered_df['PRODUCTPRICE'].mean():,.2f}"
)
col3.metric(
    "Average Satisfaction",
    f"{filtered_df['CUSTOMERSATISFACTION'].mean():.2f} / 5"
)
col4.metric(
    "Purchase Intent",
    f"{filtered_df['PURCHASEINTENT'].mean() * 100:.2f}%"
)

st.divider()

# Product category analysis
st.subheader("Customer Records by Product Category")

category_data = (
    filtered_df["PRODUCTCATEGORY"]
    .value_counts()
    .rename_axis("Product Category")
    .to_frame("Customer Records")
)

st.bar_chart(category_data)

# Brand analysis
st.subheader("Customer Records by Product Brand")

brand_data = (
    filtered_df["PRODUCTBRAND"]
    .value_counts()
    .rename_axis("Product Brand")
    .to_frame("Customer Records")
)

st.bar_chart(brand_data)

# Satisfaction analysis
st.subheader("Average Customer Satisfaction by Category")

satisfaction_data = (
    filtered_df.groupby("PRODUCTCATEGORY")["CUSTOMERSATISFACTION"]
    .mean()
    .to_frame("Average Satisfaction")
)

st.bar_chart(satisfaction_data)

# Purchase intent analysis
st.subheader("Purchase Intent by Product Category")

intent_data = (
    filtered_df.groupby("PRODUCTCATEGORY")["PURCHASEINTENT"]
    .mean()
    .mul(100)
    .to_frame("Purchase Intent (%)")
)

st.bar_chart(intent_data)

# Dataset preview
st.subheader("Filtered Dataset")
st.dataframe(filtered_df, use_container_width=True)

st.caption("Data source: Snowflake CLEAN_ELECTRONICS_DATA")
