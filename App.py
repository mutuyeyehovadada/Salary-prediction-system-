import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open("salary_prediction.pkl", "rb") as file:
    model = pickle.load(file)

st.title(" Simple Salary Predictor")

# User input
years = st.number_input("Enter Years of Experience:", min_value=0.0, max_value=100.0, value=5.0, step=0.5)

# Predict
if st.button("Predict Salary"):
    new_data = pd.DataFrame({"YearsExperience": [years]})
    prediction = model.predict(new_data)
    st.success(f"Predicted Salary: {prediction[0]:,.2f}")
