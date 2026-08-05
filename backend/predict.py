import pandas as pd
from backend.utils import load_model


def predict_heart_disease(patient):
    model = load_model()

    # Convert dictionary to DataFrame
    data = pd.DataFrame([patient])

    # Prediction
    prediction = model.predict(data)[0]

    # Probability
    probability = model.predict_proba(data)[0][1] * 100

    if prediction == 1:
        result = "High Risk of Heart Disease"
    else:
        result = "Low Risk of Heart Disease"

    return result, round(probability, 2)