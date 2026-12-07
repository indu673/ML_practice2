import streamlit as st
import pickle
import pandas as pd


with open('icecream_model.pkl', 'rb') as file:
    model = pickle.load(file)


st.title(" Ice Cream Sales Prediction")
st.write("Predict ice cream sales using Temperature and Advertisements.")


temperature = st.number_input(
    "Enter Temperature",
    min_value=0.0,
    max_value=50.0,
    value=30.0,
    step=1.0
)

advertisements = st.number_input(
    "Enter Number of Advertisements",
    min_value=0,
    max_value=20,
    value=4,
    step=1
)

if st.button("Predict Sales"):

    
    input_data = pd.DataFrame({
        'Temperature': [temperature],
        'Advertisements': [advertisements]
    })

    
    prediction = model.predict(input_data)
    
    st.success(f"Predicted Ice Cream Sales: {prediction[0]:.2f}")
