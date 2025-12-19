from typing import Dict, Any
from finagent.tools import financial_tools


async def run(state: Dict[str, Any]):
    info = state.get("company_info", {}).get("info", {})
    
    ratios = {}
    ratios.update(financial_tools.calculate_valuation_ratios(info))
    ratios.update(financial_tools.calculate_profitability_ratios(info))
    ratios.update(financial_tools.calculate_liquidity_ratios(info))
    ratios.update(financial_tools.calculate_leverage_ratios(info))
    
    score = financial_tools.financial_health_scorer(ratios)
    
    state["financial_ratios"] = ratios
    state["financial_health"] = {"score": score, "ratios": ratios}
