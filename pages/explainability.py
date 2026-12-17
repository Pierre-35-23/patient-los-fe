from pathlib import Path
import streamlit as st

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1250px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        .hero {
            padding: 2rem;
            border-radius: 16px;
            background: #14213D;
            color: white;
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            color: white;
            font-size: 2.4rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }

        .hero p {
            color: #e0f2fe;
            font-size: 1rem;
            margin-bottom: 0;
        }

        h2, h3 {
            color: #14213D;
            font-size: 1.5rem;
            font-weight: 700;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>BedAhead App</h1>
        <p>Understanding the factors behind patient length-of-stay predictions</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):
    st.subheader("Explainable AI")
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
