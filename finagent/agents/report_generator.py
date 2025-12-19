from typing import Dict, Any
from finagent.tools import chart_tools
from datetime import datetime
import pandas as pd


async def run(state: Dict[str, Any]):
    ticker = state["ticker"]
    hist = state.get("price_data", {}).get("history", {})
    charts = []
    current_price = None

    if hist:
        df = pd.DataFrame(hist)
        if "Date" not in df.columns and "date" in df.columns:
            df.rename(columns={"date": "Date"}, inplace=True)
        if "Date" not in df.columns:
            df["Date"] = pd.date_range(start="2020-01-01", periods=len(df), freq="D")

        try:
            candlestick = chart_tools.save_candlestick_chart(df, ticker)
            charts.append(candlestick)
        except Exception:
            pass

        indicators = {}
        if state.get("technical_indicators"):
            try:
                indicators["RSI"] = state["technical_indicators"]["RSI"]
            except Exception:
                pass
        try:
            ind_chart = chart_tools.save_indicator_chart(df, ticker, indicators)
            charts.append(ind_chart)
        except Exception:
            pass

        if "Close" in df.columns and len(df) > 0:
            current_price = float(df["Close"].iloc[-1])

    summary = f"Analysis for {ticker} on {datetime.utcnow().date()}"

    final = {
        "ticker": ticker,
        "analysis_date": str(datetime.utcnow().date()),
        "current_price": current_price,
        "financial_health": state.get("financial_health", {}),
        "technical_analysis": state.get("technical_indicators", {}),
        "sentiment": state.get("sentiment", {}),
        "charts": charts,
        "summary": summary,
    }
    state["charts"] = charts
    state["summary"] = summary
    state["final_report"] = final
