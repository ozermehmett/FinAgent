from typing import Dict, Any
from finagent.tools import financial_tools


async def run(state: Dict[str, Any]):
    fin = state.get("financial_data", {})
    ratios = {}
    ratios.update(financial_tools.calculate_valuation_ratios(fin.get("financials", {})))
    ratios.update(financial_tools.calculate_profitability_ratios(fin.get("financials", {})))
    ratios.update(financial_tools.calculate_liquidity_ratios(fin.get("balance_sheet", {})))
    ratios.update(financial_tools.calculate_leverage_ratios(fin.get("balance_sheet", {})))
    state["financial_ratios"] = ratios
    state["financial_health"] = {"score": financial_tools.financial_health_scorer(ratios), "ratios": ratios}
