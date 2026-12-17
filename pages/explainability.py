
from pathlib import Path
import json

import pandas as pd
import streamlit as st
import plotly.express as px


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

    data_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "shap_feature_importance.json"
    )

    if not data_path.exists():
        st.error("SHAP feature importance data could not be found.")
    else:
        with data_path.open("r") as file:
            importance = pd.DataFrame(json.load(file))

        display_names = {
            "pipeline-2__admission_type_EU OBSERVATION": "Admission type: EU observation",
            "pipeline-2__admission_type_DIRECT OBSERVATION": "Admission type: Direct observation",
            "pipeline-2__admission_type_AMBULATORY OBSERVATION": "Admission type: Ambulatory observation",
            "pipeline-2__admission_type_EW EMER.": "Admission type: EW emergency",
            "pipeline-2__admission_type_DIRECT EMER.": "Admission type: Direct emergency",
            "pipeline-2__admission_type_OBSERVATION ADMIT": "Admission type: Observation admit",
            "pipeline-2__admission_type_SURGICAL SAME DAY ADMISSION": "Admission type: Surgical same-day admission",
            "pipeline-2__admission_type_ELECTIVE": "Admission type: Elective",
            "pipeline-2__admission_type_URGENT": "Admission type: Urgent",
            "pipeline-1__age_at_admission": "Age at admission",
            "pipeline-1__prior_admissions": "Previous admissions",
            "pipeline-1__previous_heart_failure": "Previous heart failure",
            "pipeline-1__previous_diabetes": "Previous diabetes",
            "pipeline-1__previous_chronic_kidney_disease": "Previous chronic kidney disease",
            "pipeline-1__creatinine_mean": "Mean creatinine",
            "pipeline-1__bun_mean": "Mean BUN",
            "pipeline-1__sodium_mean": "Mean sodium",
            "pipeline-1__wbc_mean": "Mean white blood cell count",
            "pipeline-1__hemoglobin_mean": "Mean haemoglobin",
        }

        importance["display_name"] = importance["feature"].map(display_names)
        importance = importance.sort_values("mean_absolute_shap", ascending=True)
        chart_data = importance.tail(15)

        fig = px.bar(
            chart_data,
            x="mean_absolute_shap",
            y="display_name",
            orientation="h",
            labels={
                "mean_absolute_shap": "Average influence (absolute SHAP value)",
                "display_name": "",
            },
            title="Main factors influencing predictions",
        )

        fig.update_traces(
    marker_color="#14213D",
    texttemplate="%{x:.2f}",
    textposition="outside",
    cliponaxis=False,
)
        fig.update_layout(
            height=650,
            showlegend=False,
            title_font_color="#14213D",
            xaxis_title_font_color="#14213D",
            yaxis_title_font_color="#14213D",
            margin=dict(l=10, r=20, t=60, b=40),
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "This chart shows the average influence of each input on the model’s "
            "prolonged-stay predictions. The EU observation admission category "
            "has the largest influence in this sample, while previously recorded "
            "medical conditions have smaller contributions."
        )
