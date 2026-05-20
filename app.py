import streamlit as st
import pandas as pd 
import pickle 

st.title("House Price Prediction ML app")

st.dataframe(pd.read_csv("homeprices.csv"))

area = pickle.load(open("area.pkl", "rb"))

area_sq = st.number_input("Enter an area in SQ-FT", min_value = 500)

if st.button("Predict Price"):
    input_data = [[area_sq]]
    predicted_price = area.predict(input_data)
    st.success(f"The price for {area_sq} (sq ft) plot is : {round(predicted_price[0])}")