
import json
from pathlib import Path
import plotly.express as px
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
            background: #14213D;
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

        h2, h3 { color: #14213D; font-size: 1.5rem; font-weight: 700; }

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
        <h1>BedAhead App</h1>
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
    Welcome to BedAhead. Explore hospital admission patterns,
    patient characteristics and clinical information, and
    investigate experimental length-of-stay predictions.
    """
)

st.divider()


with st.container(border=True):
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
            f"{los['mean_days']:.0f} days",
        )

    with col3:
        st.metric(
            "Median Length of Stay",
            f"{los['median_days']:.0f} days",
        )

    with col4:
        st.metric(
            "Long-Stay Admissions",
            f"{los['long_stay_percentage']:.0f}%",
        )

    st.caption(
        f"{dataset['excluded_negative_los']:,} records with negative "
        "length of stay were excluded from these descriptive statistics."
    )



with st.container(border=True):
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
            f"{los['short_stay_percentage']:.0f}% of admissions",
        )

    with col2:
        st.metric(
            "Long Stay",
            f"{los['long_stays']:,}",
            f"{los['long_stay_percentage']:.0f}% of admissions",
        )




with st.container(border=True):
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

    with st.expander("View Admission Type Distribution", expanded=True):
        fig = px.bar(
            admission_df,
            x="count",
            y="category",
            orientation="h",
            text="count",
            color_discrete_sequence=["#14213D"],
            labels={
                "count": "Number of Admissions",
                "category": "Admission Type",
            },
        )

        fig.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside",
            cliponaxis=False,
        )

        fig.update_layout(
            height=520,
            xaxis_title="Number of Admissions",
            yaxis_title="Admission Type",
            xaxis=dict(tickformat=","),
            yaxis=dict(
                automargin=True,
                tickfont=dict(size=13),
            ),
            margin=dict(l=40, r=100, t=30, b=50),
        )

        st.plotly_chart(fig, use_container_width=True)


with st.container(border=True):
    # --------------------------------------------------
    # PATIENT DEMOGRAPHICS
    # --------------------------------------------------

    st.subheader("Patient Demographics")

    st.caption(
        "Age profile of patients included in the dataset."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Average Patient Age", f"{age['mean_years']:.0f} years")

    with col2:
        st.metric("Median Patient Age", f"{age['median_years']:.0f} years")

    age_df = pd.DataFrame(age["distribution"])


    with st.expander("View Patient Age Distribution", expanded=True):
        fig = px.bar(
            age_df,
            x="count",
            y="category",
            orientation="h",
            text="count",
            color_discrete_sequence=["#14213D"],
            labels={
                "count": "Number of Patients",
                "category": "Age Group",
            },
        )

        fig.update_layout(
            height=400,
            xaxis_title="Number of Patients",
            yaxis_title="Age Group",
            yaxis=dict(tickformat=","),
            margin=dict(l=20, r=20, t=20, b=20),
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
        "Note: The source dataset contains adult patients aged 18 and above only."
    )






with st.container(border=True):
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

    history_df["Percentage"] = history_df["Percentage"].round(0)

    with st.expander("View Medical History Charts", expanded=True):
        col1, col2 = st.columns([1.5, 1])

        with col1:
            fig = px.bar(
                history_df,
                x="Percentage",
                y="Condition",
                orientation="h",
                text="Percentage",
                color_discrete_sequence=["#14213D"],
                labels={
                    "Percentage": "Percentage of Patients",
                    "Condition": "Medical Condition",
                },
            )

            fig.update_traces(
                texttemplate="%{text:.0f}%",
                textposition="outside",
                cliponaxis=False,
            )

            fig.update_layout(
                height=400,
                xaxis_title="Percentage of Patients",
                yaxis_title="Medical Condition",
                xaxis=dict(range=[0, 100], ticksuffix="%"),
                yaxis=dict(automargin=True),
                margin=dict(l=20, r=60, t=30, b=40),
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            history_recorded = summary["overall_recording"][
                "medical_history_recorded"
            ]

            history_chart_df = pd.DataFrame({
                "Status": ["At least one condition recorded", "None recorded"],
                "Admissions": [history_recorded, 100 - history_recorded],
            })

            fig = px.pie(
                history_chart_df,
                names="Status",
                values="Admissions",
                hole=0.6,
                color="Status",
                color_discrete_map={
                    "At least one condition recorded": "#14213D",
                    "None recorded": "#DCE3EA",
                },
            )

            fig.update_traces(textinfo="percent", textposition="inside")

            fig.update_layout(
                title="Overall Medical History Recording",
                height=400,
                showlegend=True,
                margin=dict(l=10, r=10, t=50, b=10),
            )

            st.plotly_chart(fig, use_container_width=True)



with st.container(border=True):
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

    lab_df["Completion Percentage"] = (
        lab_df["Completion Percentage"].round(0)
    )

    with st.expander("View Laboratory Completion Charts", expanded=True):
        col1, col2 = st.columns([1.5, 1])

        with col1:
            fig = px.bar(
                lab_df,
                x="Completion Percentage",
                y="Laboratory Test",
                orientation="h",
                text="Completion Percentage",
                color_discrete_sequence=["#14213D"],
                labels={
                    "Completion Percentage": "Percentage of Admissions",
                    "Laboratory Test": "Laboratory Test",
                },
            )

            fig.update_traces(
                texttemplate="%{text:.0f}%",
                textposition="outside",
                cliponaxis=False,
            )

            fig.update_layout(
                height=400,
                xaxis_title="Percentage of Admissions",
                yaxis_title="Laboratory Test",
                xaxis=dict(range=[0, 100], ticksuffix="%"),
                yaxis=dict(automargin=True),
                margin=dict(l=20, r=60, t=30, b=40),
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            lab_recorded = summary["overall_recording"][
                "at_least_one_lab_performed"
            ]

            lab_chart_df = pd.DataFrame({
                "Status": ["At least one test performed", "No tests performed"],
                "Admissions": [lab_recorded, 100 - lab_recorded],
            })

            fig = px.pie(
                lab_chart_df,
                names="Status",
                values="Admissions",
                hole=0.6,
                color="Status",
                color_discrete_map={
                    "At least one test performed": "#14213D",
                    "No tests performed": "#DCE3EA",
                },
            )

            fig.update_traces(textinfo="percent", textposition="inside")

            fig.update_layout(
                title="Overall Laboratory Test Coverage",
                height=400,
                showlegend=True,
                margin=dict(l=10, r=10, t=50, b=10),
            )

            st.plotly_chart(fig, use_container_width=True)



with st.container(border=True):
    # --------------------------------------------------
    # APPLICATION NAVIGATION
    # --------------------------------------------------

    st.subheader("Explore BedAhead")

    st.markdown(
        "Navigate to the different sections of the application."
    )

    col1, col2 = st.columns(2)

    with col1:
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



    # --------------------------------------------------
    # DISCLAIMER
    # --------------------------------------------------


    st.info(
        "BedAhead is an experimental machine learning project. "
        "Its predictions have not been clinically validated and "
        "must not be used to make patient care, treatment or "
        "discharge decisions."
    )
