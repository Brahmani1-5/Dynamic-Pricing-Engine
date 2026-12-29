import streamlit as st
import pandas as pd

st.title("Dynamic Pricing Engine")
st.write("Enter product details to get best price.")

demand = st.slider("Customer Demand", 10, 500, 200)
competitor = st.number_input("Competitor Price", value=500)
season = st.selectbox("Season", ["Normal", "Festival Season"])
stock = st.slider("Stock Available", 10, 1000, 300)

if st.button("Predict Price"):
    price = 200 + demand * 1.5 + competitor * 0.3
    if season == "Festival Season":
        price += 100
    if stock < 100:
        price += 50
    st.success(f"Best Price: Rs. {price:.2f}")

st.subheader("Sample Products")
data = pd.DataFrame({
    "Product": ["Phone", "Shoes", "Watch", "Bag", "Laptop"],
    "Demand": [400, 250, 180, 120, 300],
    "Price": [15000, 2500, 3500, 1800, 55000]
})
st.dataframe(data)
