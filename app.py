import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("climate_model.pkl")

st.set_page_config(
    page_title="Climate Change Impact on India's GDP",
    layout="centered"
)

st.title("🌍 Climate Change Impact on India's Economic Growth")

st.write(
    "This app predicts India's GDP growth using climate indicators "
    "such as CO₂ emissions and average temperature."
)

# User inputs
co2 = st.number_input("CO₂ Emissions (Million Tonnes)", min_value=0.0, step=1.0)
temp = st.number_input("Average Temperature (°C)", min_value=0.0, step=0.1)

if st.button("Predict GDP Growth"):
    prediction = model.predict([[temp, co2]])
    st.success(f"📈 Predicted GDP Growth: {prediction[0]:.2f}%")
