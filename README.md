# PatientLOS – Frontend

PatientLOS is a Streamlit-based web application that provides experimental predictions of hospital length of stay using patient admission information.

The frontend communicates with a separate FastAPI backend, which serves the machine learning prediction model.

## Project architecture

- **Frontend:** Streamlit
- **Backend:** FastAPI
- **Deployment:** Streamlit Community Cloud (frontend) and Google Cloud Run (backend)
- **Current model:** `xgboost` (XGBoost)

## Prediction categories

The application predicts one of two categories:

- **Short stay:** Hospital stay under 4 days.
- **Long stay:** Hospital stay of 4 days or longer.

The deployed model uses 11 features:

- Admission type, age at admission and number of prior admissions (required)
- Previous heart failure, diabetes and chronic kidney disease (optional)
- Creatinine, BUN, sodium, white blood cell count and haemoglobin (optional)

Optional fields can be left empty if unknown. They are then sent as `null` and handled by the model as missing values, exactly as in training.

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
PATIENTLOS_API_URL = "https://patientlos-api-953315719303.europe-west1.run.app"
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

- Live app: `https://pierre-35-23-patient-los-fe-app-neojpr.streamlit.app/`
- Live API: `https://patientlos-api-953315719303.europe-west1.run.app`

## Important disclaimer

PatientLOS is an experimental machine learning project. Its predictions and probabilities have not been clinically validated and must not be used to guide patient care, treatment or discharge decisions.
