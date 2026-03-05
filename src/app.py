import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("models/model.pkl", "rb"))

st.title("Wine Quality Prediction")

fixed_acidity = st.number_input("Fixed Acidity")
volatile_acidity = st.number_input("Volatile Acidity")
citric_acid = st.number_input("Citric Acid")
residual_sugar = st.number_input("Residual Sugar")
chlorides = st.number_input("Chlorides")
free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide")
total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide")
density = st.number_input("Density")
pH = st.number_input("pH")
sulphates = st.number_input("Sulphates")
alcohol = st.number_input("Alcohol")

input_data = [
    fixed_acidity,
    volatile_acidity,
    citric_acid,
    residual_sugar,
    chlorides,
    free_sulfur_dioxide,
    total_sulfur_dioxide,
    density,
    pH,
    sulphates,
    alcohol
]

if st.button("Predict"):

    input_array = np.asarray(input_data).reshape(1, -1)

    prediction = model.predict(input_array)

    if prediction[0] == 1:
        st.success("Good Quality Wine 🍷")
    else:
        st.error("Bad Quality Wine ❌")