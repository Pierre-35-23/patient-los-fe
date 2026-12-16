
import httpx
import streamlit as st

from services.api_client import predict_patient


# --------------------------------------------------


# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1180px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        .hero {
            padding: 1.8rem 2rem;
            border-radius: 16px;
            background: linear-gradient(120deg, #102a43, #176b87);
            color: white;
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            color: white;
            font-size: 2.3rem;
            margin-bottom: 0.3rem;
            text-align: center;
        }

        .hero p {
            color: #e0f2fe;
            margin-bottom: 0;
            font-size: 1rem;
        }

        .section-caption {
            color: #64748b;
            margin-top: -0.5rem;
            margin-bottom: 1rem;
        }

        div[data-testid="stForm"] {
            border: 1px solid rgba(128, 128, 128, 0.25);
            border-radius: 14px;
            padding: 1.5rem;
        }

        div[data-testid="stMetric"] {
            background: rgba(128, 128, 128, 0.07);
            padding: 1rem;
            border-radius: 12px;
        }

        .result-heading {
            font-size: 1.35rem;
            font-weight: 650;
            margin-bottom: 0.5rem;
        }

        div.stButton > button[kind="primary"] {
    background-color: #176b87;
    color: white;
    border: 1px solid #176b87;
    font-weight: 600;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #102a43;
    border-color: #102a43;
    color: white;
}

        .disclaimer {
            background: rgba(217, 119, 6, 0.09);
            border-left: 4px solid #d97706;
            padding: 1rem;
            border-radius: 6px;
            font-size: 0.9rem;
            margin-top: 1.2rem;
        }

        footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """

<div class="hero">
    <h1>Understand and predict hospital length of stay</h1>
    <p>Hospital admission insights and length of stay predictions</p>
</div>
    """,
    unsafe_allow_html=True,
)

st.divider()


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

ADMISSION_TYPES = [
    "AMBULATORY OBSERVATION",
    "DIRECT EMER.",
    "DIRECT OBSERVATION",
    "ELECTIVE",
    "EU OBSERVATION",
    "EW EMER.",
    "OBSERVATION ADMIT",
    "SURGICAL SAME DAY ADMISSION",
    "URGENT",
]


# --------------------------------------------------
# INPUT HELPERS
# --------------------------------------------------

def optional_lab(label: str, key: str):
    """Collect an optional laboratory measurement."""

    provided = st.checkbox(
        f"Provide {label}",
        key=f"{key}_provided",
    )

    if provided:
        return st.number_input(
            label,
            key=key,
            value=0.0,
            format="%.2f",
        )

    return None


def optional_history(label: str, key: str):
    """Collect an optional medical history indicator."""

    value = st.selectbox(
        label,
        options=["Not provided", "Yes", "No"],
        key=key,
    )

    if value == "Yes":
        return 1

    if value == "No":
        return 0

    return None


# --------------------------------------------------
# PATIENT INPUT FORM
# --------------------------------------------------

st.header("1. Admission information")
st.caption("Enter the patient's basic admission details.")

col1, col2 = st.columns(2)

with col1:
    admission_type = st.selectbox(
        "Admission type",
        options=ADMISSION_TYPES,
    )

    age = st.number_input(
        "Age at admission",
        min_value=0,
        max_value=120,
        value=25,
        step=1,
        format="%d",
    )

with col2:
    prior_admissions = st.number_input(
        "Number of prior admissions",
        min_value=0,
        value=0,
        step=1,
    )

st.divider()

st.header("2. Medical history")
st.caption(
    "Select Yes or No where information is available. "
    "Leave unknown information as Not provided."
)

col1, col2, col3 = st.columns(3)

with col1:
    previous_heart_failure = optional_history(
        "Previous heart failure",
        "heart_failure",
    )

with col2:
    previous_diabetes = optional_history(
        "Previous diabetes",
        "diabetes",
    )

with col3:
    previous_chronic_kidney_disease = optional_history(
        "Previous chronic kidney disease",
        "kidney_disease",
    )

st.divider()

st.header("3. Laboratory measurements")
st.caption(
    "Select the measurements available for this patient. "
    "Their input fields will appear immediately."
)

col1, col2 = st.columns(2)

with col1:
    creatinine_mean = optional_lab(
        "Creatinine", "creatinine"
    )
    bun_mean = optional_lab(
        "Blood urea nitrogen (BUN)", "bun"
    )
    sodium_mean = optional_lab(
        "Sodium", "sodium"
    )

with col2:
    wbc_mean = optional_lab(
        "White blood cell count (WBC)", "wbc"
    )
    hemoglobin_mean = optional_lab(
        "Haemoglobin", "hemoglobin"
    )

st.divider()

submitted = st.button(
    "Generate prediction",
    type="primary",
    use_container_width=True,
)

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if submitted:

    patient_data = {
        "admission_type": admission_type,
        "age_at_admission": age,
        "prior_admissions": prior_admissions,
        "previous_heart_failure": previous_heart_failure,
        "previous_diabetes": previous_diabetes,
        "previous_chronic_kidney_disease": (
            previous_chronic_kidney_disease
        ),
        "creatinine_mean": creatinine_mean,
        "bun_mean": bun_mean,
        "sodium_mean": sodium_mean,
        "wbc_mean": wbc_mean,
        "hemoglobin_mean": hemoglobin_mean,
    }

    try:
        with st.spinner("Generating prediction..."):
            result = predict_patient(patient_data)

        category = result["predicted_category"]
        probabilities = result["probabilities"]

        short_probability = probabilities["short_stay"]
        long_probability = probabilities["long_stay"]

        st.divider()
        st.header("Prediction results")

        if category not in ["long_stay", "short_stay"]:
            st.error("The backend returned an unknown category.")
            st.stop()

        st.markdown("#### Prediction result")

        if category == "long_stay":
            result_colour = "#d97706"
            result_label = "Long stay (4 days or longer)"
        else:
            result_colour = "#176b87"
            result_label = "Short stay (under 4 days)"

        st.markdown(
            f"""
            <div style="
                background-color: {result_colour}18;
                border-left: 6px solid {result_colour};
                padding: 1.5rem;
                border-radius: 12px;
                margin-bottom: 1rem;
            ">
                <h3 style="color: {result_colour}; margin: 0;">
                    {result_label}
                </h3>
                <p style="margin: 0.5rem 0 0 0;">
                   Probability: {(long_probability if category == "long_stay" else short_probability):.1%}
                    { " " if category == "long_stay" else "" }
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption(
            f"Model version: {result['model_version']}"
        )

        st.markdown(
            """
            <div class="disclaimer">
                <strong>Important — experimental output</strong><br>
                These predictions and probabilities have not been
                clinically validated. They must not be used to
                guide patient care, treatment or discharge decisions.
            </div>
            """,
            unsafe_allow_html=True,
        )

    except httpx.HTTPStatusError as error:
        st.error(
            "The prediction service returned an error "
            f"(HTTP {error.response.status_code})."
        )
        st.caption(
            "Check the backend response or contact the API team."
        )

    except httpx.RequestError:
        st.error(
            "Unable to connect to the PatientLOS backend."
        )
        st.caption(
            "Check the API URL and your internet connection, "
            "then try again."
        )

    except (KeyError, TypeError, ValueError):
        st.error(
            "The backend returned an unexpected prediction "
            "response. Please contact the development team."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "PatientLOS | Experimental machine learning application"
)
