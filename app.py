
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PatientLOS | Hospital Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

overview = st.Page(
    "pages/overview.py",
    title="Dashboard Overview",
    icon=":material/dashboard:",
    default=True,
)

dataset = st.Page(
    "pages/dataset.py",
    title="Dataset Exploration",
    icon=":material/analytics:",
)


prediction = st.Page(
    "pages/prediction.py",
    title="Patient Prediction",
    icon=":material/patient_list:",
)

explainability = st.Page(
    "pages/explainability.py",
    title="Explainable AI",
    icon=":material/psychology:",
)

#what_if = st.Page(
    "pages/what_if.py",
    title="What-if Analysis",
    icon=":material/tune:",
)

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

pg = st.navigation(
    [
        overview,
        dataset,
        prediction,
        explainability,
        what_if,
    ],
    position="sidebar",
)


# --------------------------------------------------
# APPLICATION CREDITS
# --------------------------------------------------

with st.sidebar:
    st.divider()
    st.caption("Developed by")
    st.markdown(
        """
        Raman Baghel
        Julia Esser
        Helio Mathias
        Peter Muthee
        """
    )

pg.run()
