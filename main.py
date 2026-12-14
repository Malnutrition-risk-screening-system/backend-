import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import ChildInput, WhatIfRequest

# Point to the sibling 'models' repository containing predictor.py and .pkl models
MODELS_DIR = Path(__file__).resolve().parent.parent / "models"
if not MODELS_DIR.exists():
    raise RuntimeError(f"Models directory not found at {MODELS_DIR}. Clone the 'models' repo next to 'backend'.")

if str(MODELS_DIR) not in sys.path:
    sys.path.insert(0, str(MODELS_DIR))

from predictor import predict_all_risks, explain_child_risk, run_what_if_analysis

app = FastAPI(
    title="Child Malnutrition Risk Screening API",
    description="Risk-screening prototype using NDHS/NMICS combined data and XGBoost.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "application": "Child Malnutrition Risk Screening System",
        "status": "running",
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "predict": "/predict",
            "what_if": "/what-if",
        },
    }


@app.get("/health")
def health():
    return {"status": "ok", "models_loaded": True}


@app.post("/predict")
def predict(data: ChildInput):
    try:
        user_dict = data.model_dump()
        predictions = predict_all_risks(user_dict)
        explanations = {
            cond: explain_child_risk(user_dict, condition=cond, top_n=5)
            for cond in ["stunting", "wasting", "underweight"]
        }
        return {
            "predictions": predictions,
            "explanations": explanations,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/what-if")
def what_if(payload: WhatIfRequest):
    try:
        baseline_dict = payload.baseline.model_dump()
        comparison = run_what_if_analysis(baseline_dict, payload.changes)
        return {"comparison": comparison}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
