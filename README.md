# PatientLOS – Frontend

PatientLOS is a Streamlit-based web application that provides experimental predictions of hospital length of stay using patient admission information.

The frontend communicates with a separate FastAPI backend, which serves the machine learning prediction model.

## Project architecture

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Deployment:** Streamlit Community Cloud (frontend) and Google Cloud Run (backend)
- **Current model:** `model_3f_logreg` (Logistic Regression)

## Prediction categories

The application predicts one of two categories:

- **Short stay:** Hospital stay under 4 days.
- **Long stay:** Hospital stay of 4 days or longer.

The currently deployed model uses three features:

- Admission type
- Age at admission
- Number of prior admissions

Additional medical-history and laboratory fields may be collected by the interface, but they are not used by the current model.

## Requirements

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)
- Access to the PatientLOS FastAPI backend

## Local installation

Clone the repository:

```bash
git clone git@github.com:Pierre-35-23/patient-los-fe.git
cd patient-los-fe
```

Install the project dependencies:

```bash
uv sync
```

## API configuration

The frontend requires the URL of the PatientLOS backend.

For local development, create:

`.streamlit/secrets.toml`

Add:

```toml
PATIENTLOS_API_URL = "https://patientlos-api-ozb5ciha4q-ew.a.run.app"
```

The application also supports the `PATIENTLOS_API_URL` environment variable.

Do not commit secrets or private configuration files to GitHub.

## Running the application

Start the Streamlit application:

```bash
uv run streamlit run app.py
```

Streamlit will provide a local URL, usually:

`http://localhost:8501`

## Deployment

The frontend is designed for deployment through Streamlit Community Cloud.

1. Connect the GitHub repository to Streamlit Community Cloud.
2. Select `app.py` as the application entry point.
3. Configure `PATIENTLOS_API_URL` in the application's Secrets settings.
4. Deploy the application.

The backend remains independently hosted on Google Cloud Run.

## Important disclaimer

PatientLOS is an experimental machine learning project. Its predictions and probabilities have not been clinically validated and must not be used to guide patient care, treatment or discharge decisions.
