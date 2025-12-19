from typing import Dict, Any
import pandas as pd
from finagent.tools import technical_tools


async def run(state: Dict[str, Any]):
    hist = state.get("price_data", {}).get("history", {})
    if not hist:
        state["technical_indicators"] = {}
        return
    df = pd.DataFrame(hist)
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    rsi = technical_tools.calculate_rsi(df["Close"], period=14)
    macd = technical_tools.calculate_macd(df["Close"]) 
    bb = technical_tools.calculate_bollinger(df["Close"]) 
    state["technical_indicators"] = {
        "RSI": rsi.fillna(0).tolist(),
        "MACD": {k: v.fillna(0).tolist() for k, v in macd.items()},
        "Bollinger": {k: v.fillna(0).tolist() for k, v in bb.items()},
    }
