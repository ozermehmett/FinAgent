from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class AnalyzeResponse(BaseModel):
    ticker: str
    analysis_date: str
    current_price: float
    financial_health: Dict[str, Any]
    technical_analysis: Dict[str, Any]
    sentiment: Dict[str, Any]
    charts: List[str]
    summary: str
