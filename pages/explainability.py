from pathlib import Path
import streamlit as st

# Find the assets folder beside app.py
assets = Path(__file__).resolve().parents[1] / "assets"

st.header("Explainable AI")
st.write("Explore which features influence the model’s predictions.")

image_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "xgboost_shap_feature_importance.png"
)

st.image(str(image_path))

st.caption(
    "This chart shows the average influence of each input on the model’s "
    "prolonged-stay predictions. "
    "The EU observation admission category has the largest influence in "
    "this sample, while previously recorded medical conditions have "
    "smaller contributions."
)
