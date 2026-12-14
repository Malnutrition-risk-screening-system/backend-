import sys
from pathlib import Path
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import app

client = TestClient(app)

SAMPLE_INPUT = {
    "child_age_months": 18,
    "child_sex": "Female",
    "birth_weight_kg": 2.2,
    "birth_size": "Small",
    "had_diarrhea_2wk": "Yes",
    "currently_breastfeeding": "Yes",
    "mother_age_years": 22,
    "mother_education": "Basic",
    "wealth_quintile": "Poorest",
    "province": "Karnali",
    "residence": "Rural",
    "improved_water": "No",
    "improved_toilet": "No",
}


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_predict_valid():
    res = client.post("/predict", json=SAMPLE_INPUT)
    assert res.status_code == 200
    body = res.json()
    for cond in ["stunting", "wasting", "underweight"]:
        assert cond in body["predictions"]
        assert cond in body["explanations"]
        assert body["predictions"][cond]["risk_level"] in ["Low Risk", "Moderate Risk", "High Risk"]


def test_predict_missing_birth_weight():
    payload = SAMPLE_INPUT.copy()
    payload["birth_weight_kg"] = None
    res = client.post("/predict", json=payload)
    assert res.status_code == 200


def test_predict_invalid_age():
    payload = SAMPLE_INPUT.copy()
    payload["child_age_months"] = 90
    res = client.post("/predict", json=payload)
    assert res.status_code == 422


def test_what_if():
    res = client.post(
        "/what-if",
        json={
            "baseline": SAMPLE_INPUT,
            "changes": {"wealth_quintile": "Middle", "improved_toilet": "Yes"},
        },
    )
    assert res.status_code == 200
    comp = res.json()["comparison"]
    assert "before_percent" in comp["stunting"]
    assert "after_percent" in comp["stunting"]
