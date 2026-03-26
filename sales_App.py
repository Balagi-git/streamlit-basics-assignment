import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Dashboard")
st.subheader("Filter and explore product sales data")

# Create hardcoded DataFrame
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Watch"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Accessories"],
    "Sales": [50000, 15000, 30000, 12000, 20000]
}

df = pd.DataFrame(data)

# Create category filter
st.sidebar.header("Filter Options")
categories = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select Category", categories)

# Filter DataFrame
filtered_df = df[df["Category"] == selected_category]

# Display filtered data
st.dataframe(filtered_df)
st.line_chart(filtered_df.set_index("Product")["Sales"])