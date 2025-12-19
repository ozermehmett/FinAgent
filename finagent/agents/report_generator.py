from typing import Dict, Any
from finagent.tools import chart_tools
from datetime import datetime
import pandas as pd


async def run(state: Dict[str, Any]):
    ticker = state["ticker"]
    hist = state.get("price_data", {}).get("history", {})
    charts = []
    if hist:
        df = pd.DataFrame(hist)
        # ensure Date column exists
        if "Date" not in df.columns and "date" in df.columns:
            df["Date"] = df["date"]
        candlestick = chart_tools.save_candlestick_chart(df, ticker)
        charts.append(candlestick)
        indicators = {}
        if state.get("technical_indicators"):
            # attach a simplified RSI series if available
            try:
                indicators["RSI"] = state["technical_indicators"]["RSI"]
            except Exception:
                pass
        ind_chart = chart_tools.save_indicator_chart(df, ticker, indicators)
        charts.append(ind_chart)

    # Summary placeholder
    summary = f"Analysis for {ticker} on {datetime.utcnow().date()}"

    final = {
        "ticker": ticker,
        "analysis_date": str(datetime.utcnow().date()),
        "current_price": (df["Close"].iloc[-1] if hist else None),
        "financial_health": state.get("financial_health", {}),
        "technical_analysis": state.get("technical_indicators", {}),
        "sentiment": state.get("sentiment", {}),
        "charts": charts,
        "summary": summary,
    }
    state["charts"] = charts
    state["summary"] = summary
    state["final_report"] = final
