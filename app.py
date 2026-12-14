
import httpx
import streamlit as st

from services.api_client import predict_patient


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PatientLOS | Length of Stay",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)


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
        <h1>PatientLOS</h1>
        <p>Hospital Length of Stay Prediction</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    An experimental machine learning application that estimates
    whether a hospital admission may result in a stay of under
    four days or four days and longer.
    """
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

with st.form("patient_form"):

    st.header("1. Admission information")
    st.caption(
        "Enter the patient's basic admission details."
    )

    col1, col2 = st.columns(2)

    with col1:
        admission_type = st.selectbox(
            "Admission type",
            options=ADMISSION_TYPES,
        )

        age = st.number_input(
            "Age at admission",
            min_value=0.0,
            max_value=120.0,
            value=50.0,
            step=1.0,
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
        "Enter any available laboratory results. Leave fields unselected if the information is unavailable."
        "Values are passed to the backend in the units "
        "expected by its model."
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

    submitted = st.form_submit_button(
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

        if category == "long_stay":
            st.warning(
                "Predicted category: Long stay "
                "(4 days or longer)"
            )
        elif category == "short_stay":
            st.success(
                "Predicted category: Short stay "
                "(under 4 days)"
            )
        else:
            st.error("The backend returned an unknown category.")
            st.stop()

        st.markdown("#### Predicted probability distribution")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Short stay",
                f"{short_probability:.1%}",
            )
            st.progress(
                max(0.0, min(1.0, short_probability))
            )

        with col2:
            st.metric(
                "Long stay",
                f"{long_probability:.1%}",
            )
            st.progress(
                max(0.0, min(1.0, long_probability))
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
