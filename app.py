import streamlit as st
import pandas as pd
import joblib

model = joblib.load('Loan_model(2).pkl')


st.title("Loan Approval Prediction System")


st.write("Enter your financial details to check loan approval status")



income = st.number_input(
    "Income",
    min_value=0,
    value=50000
)

credit_score = st.number_input(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=650
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0,
    value=1000000
)


if st.button("Check Loan Approval"):

    
    input_data = pd.DataFrame({
        'Income': [income],
        'Credit_Score': [credit_score],
        'Loan_Amount': [loan_amount]
    })

    
    prediction = model.predict(input_data)

    # Display result
    if prediction[0] == 1:
        st.success("Loan Approved! ")
    else:
        st.error("Loan Not Approved! ")
