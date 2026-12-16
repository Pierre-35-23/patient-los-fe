
import json
from pathlib import Path

import pandas as pd
import streamlit as st


# --------------------------------------------------
# LOAD DASHBOARD DATA
# --------------------------------------------------

DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "dashboard_summary.json"
)

try:
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        summary = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    st.error("Dashboard data could not be loaded.")
    st.stop()


dataset = summary["dataset"]
los = summary["length_of_stay"]
age = summary["age"]


# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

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
            background: linear-gradient(120deg, #102a43, #176b87);
            color: white;
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            color: white;
            font-size: 2.4rem;
            margin-bottom: 0.5rem;
        }

        .hero p {
            color: #e0f2fe;
            font-size: 1rem;
            margin-bottom: 0;
        }

        .section-caption {
            color: #64748b;
            font-size: 0.9rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>PatientLOS</h1>
        <p>
            Hospital admission analytics and
            length-of-stay insights
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    Welcome to PatientLOS. Explore hospital admission patterns,
    patient characteristics and clinical information, and
    investigate experimental length-of-stay predictions.
    """
)

st.divider()


# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("Dataset at a Glance")

st.caption(
    "Overview of the admissions included in the dashboard analysis."
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Admissions",
        f"{dataset['valid_admissions']:,}",
    )

with col2:
    st.metric(
        "Average Length of Stay",
        f"{los['mean_days']:.2f} days",
    )

with col3:
    st.metric(
        "Median Length of Stay",
        f"{los['median_days']:.2f} days",
    )

with col4:
    st.metric(
        "Long-Stay Admissions",
        f"{los['long_stay_percentage']:.2f}%",
    )

st.caption(
    f"{dataset['excluded_negative_los']:,} records with negative "
    "length of stay were excluded from these descriptive statistics."
)

st.divider()


# --------------------------------------------------
# LENGTH OF STAY
# --------------------------------------------------

st.subheader("Hospital Length of Stay")

st.caption(
    "Distribution of admissions by the four-day length-of-stay threshold."
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Short Stay",
        f"{los['short_stays']:,}",
        f"{los['short_stay_percentage']:.2f}% of admissions",
    )

with col2:
    st.metric(
        "Long Stay",
        f"{los['long_stays']:,}",
        f"{los['long_stay_percentage']:.2f}% of admissions",
    )

los_chart = pd.DataFrame(
    {
        "Admission Category": [
            "Short stay (<4 days)",
            "Long stay (4+ days)",
        ],
        "Admissions": [
            los["short_stays"],
            los["long_stays"],
        ],
    }
)

st.bar_chart(
    los_chart,
    x="Admission Category",
    y="Admissions",
    color="#176b87",
)

st.divider()


# --------------------------------------------------
# ADMISSION TYPE DISTRIBUTION
# --------------------------------------------------

st.subheader("Admission Types")

st.caption(
    "Breakdown of hospital admissions by recorded admission category."
)

admission_df = pd.DataFrame(summary["admission_types"])

admission_df = admission_df.sort_values(
    "count",
    ascending=True,
)

st.bar_chart(
    admission_df,
    x="category",
    y="count",
    horizontal=True,
    color="#176b87",
)

st.divider()


# --------------------------------------------------
# PATIENT DEMOGRAPHICS
# --------------------------------------------------

st.subheader("Patient Demographics")

st.caption(
    "Age profile of patients included in the dataset."
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Average Patient Age", f"{age['mean_years']:.1f} years")

with col2:
    st.metric("Median Patient Age", f"{age['median_years']:.1f} years")

age_df = pd.DataFrame(age["distribution"])

st.bar_chart(
    age_df,
    x="category",
    y="count",
    color="#27856b",
)

st.divider()


# --------------------------------------------------
# MEDICAL HISTORY
# --------------------------------------------------

st.subheader("Recorded Medical History")

st.caption(
    "Percentage of admissions with each recorded previous condition."
)

history_labels = {
    "previous_heart_failure": "Previous Heart Failure",
    "previous_diabetes": "Previous Diabetes",
    "previous_chronic_kidney_disease": (
        "Previous Chronic Kidney Disease"
    ),
}

history_df = pd.DataFrame(
    [
        {
            "Condition": label,
            "Percentage": summary["medical_history_percentage"][key],
        }
        for key, label in history_labels.items()
    ]
)

st.bar_chart(
    history_df,
    x="Condition",
    y="Percentage",
    horizontal=True,
    color="#176b87",
)

st.divider()


# --------------------------------------------------
# LABORATORY COMPLETION
# --------------------------------------------------

st.subheader("Laboratory Test Completion")

st.caption(
    "Percentage of admissions with a recorded laboratory test."
)

lab_labels = {
    "creatinine": "Creatinine",
    "bun": "Blood Urea Nitrogen (BUN)",
    "sodium": "Sodium",
    "wbc": "White Blood Cell Count",
    "hemoglobin": "Haemoglobin",
}

lab_df = pd.DataFrame(
    [
        {
            "Laboratory Test": label,
            "Completion Percentage": (
                summary["laboratory_completion_percentage"][key]
            ),
        }
        for key, label in lab_labels.items()
    ]
)

st.bar_chart(
    lab_df,
    x="Laboratory Test",
    y="Completion Percentage",
    horizontal=True,
    color="#27856b",
)

st.divider()


# --------------------------------------------------
# APPLICATION NAVIGATION
# --------------------------------------------------

st.subheader("Explore PatientLOS")

st.markdown(
    "Navigate to the different sections of the application."
)

col1, col2 = st.columns(2)

with col1:
    st.page_link(
        "pages/dataset.py",
        label="Explore the Dataset",
        icon=":material/analytics:",
    )

    st.page_link(
        "pages/prediction.py",
        label="Generate a Patient Prediction",
        icon=":material/patient_list:",
    )

with col2:
    st.page_link(
        "pages/explainability.py",
        label="Explore Explainable AI",
        icon=":material/psychology:",
    )

    st.page_link(
        "pages/what_if.py",
        label="Explore What-if Analysis",
        icon=":material/tune:",
    )


# --------------------------------------------------
# DISCLAIMER
# --------------------------------------------------

st.divider()

st.info(
    "PatientLOS is an experimental machine learning project. "
    "Its predictions have not been clinically validated and "
    "must not be used to make patient care, treatment or "
    "discharge decisions."
)
