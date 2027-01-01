
import streamlit as st
import pickle
import numpy as np

with open('house_price_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("House Price Prediction System")

age = st.number_input("House Age", min_value=1)
rooms = st.number_input("Total Rooms", min_value=1)
bedrooms = st.number_input("Total Bedrooms", min_value=1)
population = st.number_input("Population", min_value=1)
households = st.number_input("Households", min_value=1)
income = st.number_input("Median Income", min_value=0.1)

if st.button("Predict"):
    data = np.array([[age, rooms, bedrooms,
                      population, households, income]])
    result = model.predict(data)
    st.success(f"Predicted Price: ${result[0]:,.2f}")
