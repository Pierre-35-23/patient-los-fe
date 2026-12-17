import os

import httpx
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError


def get_api_base_url() -> str:
    """Get the backend URL from secrets, environment, or deployed default."""

    try:
        secret_url = st.secrets.get("PATIENTLOS_API_URL")
    except StreamlitSecretNotFoundError:
        secret_url = None

    return (
        secret_url
        or os.getenv("PATIENTLOS_API_URL")
        or "https://patientlos-api-953315719303.europe-west1.run.app"
    ).rstrip("/")


def predict_patient(patient_data: dict) -> dict:
    """Send patient data to the PatientLOS prediction API."""

    payload = {
        "patient_data": patient_data,
        "model_version": "xgboost",
    }

    response = httpx.post(
        f"{get_api_base_url()}/predict",
        json=payload,
        timeout=30.0,
    )

    response.raise_for_status()

    return response.json()
