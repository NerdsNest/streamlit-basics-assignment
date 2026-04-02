import streamlit as st
import pandas as pd

# Title and subheader
st.title("📊 Simple Sales Dashboard")
st.subheader("Interactive sales summary by category")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Pants", "Tablet", "Shoes"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics", "Clothing"],
    "Sales": [50000, 2000, 30000, 2500, 15000, 3000]
}

df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Filter Options")
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# Filter data
filtered_df = df[df["Category"] == category]

# Display filtered data
st.write(f"### Showing data for: {category}")
st.dataframe(filtered_df)

# Line chart
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])