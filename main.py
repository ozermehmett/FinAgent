from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from finagent.core.config import settings
from finagent.core.graph import run_analysis_flow

app = FastAPI()


class AnalyzeRequest(BaseModel):
    ticker: str


@app.post("/analyze")
async def analyze(req: AnalyzeRequest):
    ticker = req.ticker.strip().upper()
    if not ticker:
        raise HTTPException(status_code=400, detail="ticker is required")

    result = await run_analysis_flow(ticker)
    return result
