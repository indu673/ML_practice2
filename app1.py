import streamlit as st
import pickle
import pandas as pd


with open('car_price_model.pkl', 'rb') as file:
    model = pickle.load(file)


st.set_page_config(
    page_title="Car Price Prediction",
    page_icon=" car",
    layout="centered"
)


st.title(" Car Price Prediction")
st.write("Predict the estimated price of a used car.")

st.divider()

st.subheader("Enter Car Details")

car_age = st.number_input(
    "Car Age (Years)",
    min_value=0,
    max_value=30,
    value=5,
    step=1
)

kilometers = st.number_input(
    "Kilometers Driven",
    min_value=0,
    max_value=500000,
    value=50000,
    step=1000
)

mileage = st.number_input(
    "Mileage (km/l)",
    min_value=1.0,
    max_value=50.0,
    value=18.0,
    step=0.5
)


if st.button("Predict Car Price", type="primary"):

    input_data = pd.DataFrame(
        [[car_age, kilometers, mileage]],
        columns=[
            'Car_Age',
            'Kilometers_Driven',
            'Mileage'
        ]
    )

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Car Price: ₹ {prediction[0]:.2f} Lakhs"
    )

    st.info("Prediction generated using Linear Regression.")
