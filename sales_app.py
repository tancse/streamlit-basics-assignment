import streamlit as st
import pandas as pd

# Task 1 — Build the App

st.title("Sales Dashboard")
st.subheader("Analyze product sales by category")

data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Sales": [150, 200, 120, 90, 130]
}

df = pd.DataFrame(data)

# Task 2 — Sidebar Filter

st.sidebar.header("Filter Options")
category_options = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select Category", category_options)

filtered_df = df[df["Category"] == selected_category]

# Show filtered data
st.write(f"### Sales Data for {selected_category}")
st.dataframe(filtered_df)

# Line chart of Sales
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])