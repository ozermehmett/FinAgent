import yfinance as yf
import pandas as pd
from typing import Dict, Any


def get_stock_data(ticker: str, period: str = "1y") -> Dict[str, Any]:
    tk = yf.Ticker(ticker)
    hist = tk.history(period=period)
    return {"history": hist.reset_index().to_dict(orient="list")}


def get_financial_statements(ticker: str) -> Dict[str, Any]:
    tk = yf.Ticker(ticker)
    # yfinance returns DataFrames; convert to dicts
    return {
        "financials": tk.financials.fillna(0).to_dict(),
        "balance_sheet": tk.balance_sheet.fillna(0).to_dict(),
        "cashflow": tk.cashflow.fillna(0).to_dict(),
    }


def get_company_info(ticker: str) -> Dict[str, Any]:
    tk = yf.Ticker(ticker)
    info = tk.info if hasattr(tk, "info") else {}
    return {"info": info}
