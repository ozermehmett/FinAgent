from typing import Dict, Any
from finagent.tools import chart_tools
from datetime import datetime
import pandas as pd
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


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

    summary = generate_executive_summary(state, ticker, current_price)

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


def generate_executive_summary(state: Dict[str, Any], ticker: str, current_price: float) -> str:
    fin_health = state.get("financial_health", {})
    tech = state.get("technical_indicators", {})
    sentiment = state.get("sentiment", {})
    
    prompt = f"""Generate a concise executive summary for {ticker} stock analysis:

Current Price: ${current_price}
Financial Health Score: {fin_health.get('score', 'N/A')}/100
Key Ratios: P/E={fin_health.get('ratios', {}).get('PE')}, ROE={fin_health.get('ratios', {}).get('ROE')}%

Technical: 
- Trend: {tech.get('trend', 'unknown')}
- RSI: {tech.get('RSI_current', 'N/A')}
- Support: ${tech.get('support')}, Resistance: ${tech.get('resistance')}
- Signals: {', '.join(tech.get('signals', []))}

Sentiment Score: {sentiment.get('score', 50)}/100
Key Themes: {', '.join(sentiment.get('themes', []))}

Provide a 3-4 sentence investment summary covering financial health, technical position, and market sentiment. Be direct and actionable."""

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
            temperature=0.7
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"Analysis for {ticker} on {datetime.utcnow().date()}: Price ${current_price}, Health Score {fin_health.get('score')}/100, {tech.get('trend', 'unknown')} trend."
