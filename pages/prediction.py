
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
            background: #14213D;
            color: white;
            margin-bottom: 1.5rem;
        }

        .hero h1 {
            color: white;
            font-size: 2.3rem;
            margin-bottom: 0.3rem;
        }

        .hero p {
            color: #F8F0E4;
            margin-bottom: 0;
            font-size: 1rem;
        }

        .section-head {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .section-head h3 {
            margin: 0;
            padding: 0;
            font-size: 1.5rem;
        }

        .section-num {
            width: 2rem;
            height: 2rem;
            border-radius: 50%;
            background: rgba(184, 64, 15, 0.10);
            color: #B8400F;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            flex-shrink: 0;
        }

        .section-caption {
            color: #4D4B47;
            margin: 0.25rem 0 1rem 2.75rem;
            font-size: 0.9rem;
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
            background-color: #14213D;
            color: white;
            border: 1px solid #14213D;
            min-height: 3.25rem;
        }

        div.stButton > button[kind="primary"]:hover {
            background-color: #2A3550;
            border-color: #2A3550;
            color: white;
        }

        div.stButton > button[kind="primary"] p {
            font-size: 1.05rem;
            font-weight: 600;
        }

        .disclaimer {
            background: rgba(184, 64, 15, 0.08);
            border-left: 4px solid #B8400F;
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

# --------------------------------------------------
#  CONSTANTS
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

ADMISSION_TYPE_LABELS = {
    "AMBULATORY OBSERVATION": "Ambulatory observation",
    "DIRECT EMER.": "Direct emergency admission",
    "DIRECT OBSERVATION": "Direct observation admission",
    "ELECTIVE": "Elective admission",
    "EU OBSERVATION": "Emergency unit observation",
    "EW EMER.": "Emergency ward emergency admission",
    "OBSERVATION ADMIT": "Observation admission",
    "SURGICAL SAME DAY ADMISSION": "Surgical same-day admission",
    "URGENT": "Urgent admission",
}


# --------------------------------------------------
# INPUT HELPERS
# --------------------------------------------------

def section_header(number: int, title: str, caption: str):
    """Show a numbered section title with a short caption."""

    st.markdown(
        f"""
        <div class="section-head">
            <span class="section-num">{number}</span>
            <h3>{title}</h3>
        </div>
        <div class="section-caption">{caption}</div>
        """,
        unsafe_allow_html=True,
    )

def optional_lab(label: str, key: str, unit: str):
    """Collect an optional laboratory measurement."""

    provided = st.checkbox(
        f"Provide {label} ({unit})",
        key=f"{key}_provided",
    )

    if provided:
        return st.number_input(
            f"{label} ({unit})",
            key=key,
            value=0.0,
            format="%.2f",
            label_visibility="collapsed",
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


with st.container(border=True):
    section_header(
        1,
        "Admission information",
        "Enter the patient's basic admission details.",
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        admission_type = st.selectbox(
            "Admission type",
            options=ADMISSION_TYPES,
            format_func=lambda value: ADMISSION_TYPE_LABELS[value],
        )

    with col2:
        age = st.number_input(
            "Age at admission",
            min_value=0,
            max_value=120,
            value=25,
            step=1,
            format="%d",
        )

    with col3:
        prior_admissions = st.number_input(
            "Number of prior admissions",
            min_value=0,
            value=0,
            step=1,
        )

with st.container(border=True):
    section_header(
        2,
        "Medical history",
        "Select Yes or No where information is available. "
        "Leave unknown information as Not provided.",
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

with st.container(border=True):
    section_header(
        3,
        "Laboratory measurements",
        "Select the measurements available for this patient. "
        "Their input fields will appear immediately.",
    )

# --------------------------------------------------
# PATIENT INPUT FORM
# --------------------------------------------------



    col1, col2 = st.columns(2)

    with col1:
        creatinine_mean = optional_lab(
            "Creatinine", "creatinine", "mg/dL"
        )
        bun_mean = optional_lab(
            "Blood urea nitrogen (BUN)", "bun", "mg/dL"
        )
        sodium_mean = optional_lab(
            "Sodium", "sodium", "mEq/L"
        )

    with col2:
        wbc_mean = optional_lab(
            "White blood cell count (WBC)", "wbc", "K/µL"
        )
        hemoglobin_mean = optional_lab(
            "Haemoglobin", "hemoglobin", "g/dL"
        )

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
            result_colour = "#B8400F"
            result_label = "Long stay (4 days or longer)"
        else:
            result_colour = "#14213D"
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
  "BedAhead | Experimental machine learning application"
)
