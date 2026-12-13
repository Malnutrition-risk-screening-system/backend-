# Malnutrition Risk Screening — Backend

FastAPI backend for the Child Malnutrition Risk-Screening Web Application.

## Folder Requirement
Keep the `models` repository cloned right next to `backend`:
```text
malnutrition-risk-screener/
├── backend/
├── frontend/
└── models/
```

## Setup & Run
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

- API Docs (Swagger UI): `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

## Run Tests
```powershell
pytest
```
