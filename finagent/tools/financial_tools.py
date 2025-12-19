from typing import Dict, Any
import pandas as pd


def safe_div(a, b):
    try:
        return float(a) / float(b) if b and abs(float(b)) > 0.0001 else None
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def calculate_valuation_ratios(info: Dict[str, Any]) -> Dict[str, float]:
    pe = info.get("trailingPE") or info.get("forwardPE")
    pb = info.get("priceToBook")
    ps = info.get("priceToSalesTrailing12Months")
    return {
        "PE": round(pe, 2) if pe else None,
        "PB": round(pb, 2) if pb else None,
        "PS": round(ps, 2) if ps else None
    }


def calculate_profitability_ratios(info: Dict[str, Any]) -> Dict[str, float]:
    roe = info.get("returnOnEquity")
    roa = info.get("returnOnAssets")
    gross_margin = info.get("grossMargins")
    profit_margin = info.get("profitMargins")
    return {
        "ROE": round(roe * 100, 2) if roe else None,
        "ROA": round(roa * 100, 2) if roa else None,
        "gross_margin": round(gross_margin * 100, 2) if gross_margin else None,
        "profit_margin": round(profit_margin * 100, 2) if profit_margin else None
    }


def calculate_liquidity_ratios(info: Dict[str, Any]) -> Dict[str, float]:
    current_ratio = info.get("currentRatio")
    quick_ratio = info.get("quickRatio")
    return {
        "current_ratio": round(current_ratio, 2) if current_ratio else None,
        "quick_ratio": round(quick_ratio, 2) if quick_ratio else None
    }


def calculate_leverage_ratios(info: Dict[str, Any]) -> Dict[str, float]:
    debt_to_equity = info.get("debtToEquity")
    return {
        "debt_to_equity": round(debt_to_equity / 100, 2) if debt_to_equity else None
    }


def financial_health_scorer(ratios: Dict[str, Any]) -> float:
    score = 50.0
    pe = ratios.get("PE")
    if pe and 10 < pe < 25:
        score += 10
    elif pe and pe > 30:
        score -= 5
    
    roe = ratios.get("ROE")
    if roe and roe > 15:
        score += 15
    elif roe and roe < 5:
        score -= 10
    
    current_ratio = ratios.get("current_ratio")
    if current_ratio and current_ratio > 1.5:
        score += 10
    elif current_ratio and current_ratio < 1:
        score -= 10
    
    debt_to_equity = ratios.get("debt_to_equity")
    if debt_to_equity and debt_to_equity < 0.5:
        score += 10
    elif debt_to_equity and debt_to_equity > 2:
        score -= 15
    
    return min(100, max(0, round(score, 1)))
