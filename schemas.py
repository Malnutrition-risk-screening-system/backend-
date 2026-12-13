from typing import Literal, Optional, Dict, Any
from pydantic import BaseModel, Field


class ChildInput(BaseModel):
    child_age_months: int = Field(..., ge=0, le=59)
    child_sex: Literal["Male", "Female"]
    birth_weight_kg: Optional[float] = Field(default=None, ge=0.5, le=6.0)
    birth_size: Literal["Small", "Average", "Large"]
    had_diarrhea_2wk: Literal["Yes", "No"]
    currently_breastfeeding: Literal["Yes", "No"]

    mother_age_years: int = Field(..., ge=15, le=49)
    mother_education: Literal["None", "Basic", "Secondary", "Higher"]

    wealth_quintile: Literal["Poorest", "Poorer", "Middle", "Richer", "Richest"]
    province: Literal[
        "Koshi", "Madhesh", "Bagmati", "Gandaki",
        "Lumbini", "Karnali", "Sudurpashchim"
    ]
    residence: Literal["Urban", "Rural"]
    improved_water: Literal["Yes", "No"]
    improved_toilet: Literal["Yes", "No"]


class WhatIfRequest(BaseModel):
    baseline: ChildInput
    changes: Dict[str, Any]
