"""
ML utilities for HealthShield AI.

This module is intentionally the ONLY place that touches the trained
Random Forest model. It loads `rf_model.pkl` exactly as it was saved
(no retraining, no pipeline changes) and exposes small, well-documented
helper functions that the views can call.

Feature order expected by the model (do not change):
    1. Age (yrs)
    2. Gender            -> male: 0, female: 1
    3. Health Insurance Cover (in Lakhs)
    4. BMI                -> calculated from height & weight
"""

from functools import lru_cache

import numpy as np
from django.conf import settings

GENDER_MAP = {
    'male': 0,
    'female': 1,
}

# Standard insurance cover options offered on the form (in Lakhs / INR).
COVER_OPTIONS = [3, 5, 10, 15, 20, 25]


@lru_cache(maxsize=1)
def get_model():
    """
    Load the pre-trained Random Forest model from disk.

    Cached with lru_cache so the pickle file is only ever read once
    per process, no matter how many predictions are requested.
    """
    import pickle

    with open(settings.ML_MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
    return model


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """BMI = weight (kg) / (height (m))^2"""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 2)


def bmi_category(bmi: float) -> dict:
    """
    Classify a BMI value into a human-friendly category.

    Returns a dict with a label and a UI 'tone' so templates can
    color-code the result without any extra logic.
    """
    if bmi < 18.5:
        return {'label': 'Underweight', 'tone': 'info'}
    if bmi < 25:
        return {'label': 'Normal', 'tone': 'success'}
    if bmi < 30:
        return {'label': 'Overweight', 'tone': 'warning'}
    return {'label': 'Obese', 'tone': 'danger'}


def encode_gender(gender: str) -> int:
    return GENDER_MAP.get(gender.lower(), 0)


def predict_premium(age: int, gender: str, cover: float, bmi: float) -> float:
    """
    Run the Random Forest model on a single set of inputs and return
    the predicted annual premium, rounded to the nearest rupee.

    Feature order is fixed: [Age, Gender, Health Insurance Cover, BMI]
    """
    model = get_model()
    gender_encoded = encode_gender(gender)

    features = np.array([[age, gender_encoded, cover, bmi]])
    prediction = model.predict(features)[0]

    return round(float(prediction), 2)
