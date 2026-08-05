import streamlit as st
from backend.predict import predict_heart_disease

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Prediction System")

st.write("Enter the patient information below.")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input("Age", 1, 120, 45)

    sex = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    cp = st.selectbox(
        "Chest Pain Type",
        [0,1,2,3]
    )

    trestbps = st.number_input(
        "Resting Blood Pressure",
        value=120
    )

    chol = st.number_input(
        "Cholesterol",
        value=200
    )

    fbs = st.selectbox(
        "Fasting Blood Sugar >120",
        [0,1]
    )

    restecg = st.selectbox(
        "Rest ECG",
        [0,1,2]
    )

with col2:

    thalach = st.number_input(
        "Maximum Heart Rate",
        value=150
    )

    exang = st.selectbox(
        "Exercise Induced Angina",
        [0,1]
    )

    oldpeak = st.number_input(
        "Old Peak",
        value=1.0
    )

    slope = st.selectbox(
        "Slope",
        [0,1,2]
    )

    ca = st.selectbox(
        "Major Vessels",
        [0,1,2,3,4]
    )

    thal = st.selectbox(
        "Thalassemia",
        [0,1,2,3]
    )

if st.button("Predict"):

    gender = 1 if sex == "Male" else 0

    patient = {
        "age": age,
        "sex": gender,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }

    prediction, probability = predict_heart_disease(patient)

    st.success(prediction)

    st.write(f"Risk Probability: {probability}%")