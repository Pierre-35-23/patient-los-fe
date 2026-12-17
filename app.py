import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BedAhead | Hospital Analytics",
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
)

prediction = st.Page(
    "pages/prediction.py",
    title="Patient Prediction",
    icon=":material/patient_list:",
    default=True,
)

explainability = st.Page(
    "pages/explainability.py",
    title="Explainable AI",
    icon=":material/psychology:",
)

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

pg = st.navigation(
    [
        prediction,
        overview,
        explainability,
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
        "[Raman Baghel](https://www.linkedin.com/in/raman-baghel/)"
    )
    st.markdown(
        "[Julia Esser](https://www.linkedin.com/in/jesser2903/)"
    )
    st.markdown(
        "[Helio Mathias](https://www.linkedin.com/in/heliomathias/)"
    )
    st.markdown("[Peter Muthee](http://www.linkedin.com/in/peter-muthee-3b6017457)")


pg.run()
