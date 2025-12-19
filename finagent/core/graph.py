from typing import TypedDict
import asyncio
from finagent.agents import data_collection, technical_analysis, financial_analysis, sentiment_analysis, report_generator


class AnalysisState(TypedDict):
    ticker: str
    price_data: dict
    financial_data: dict
    news_articles: list
    technical_indicators: dict
    financial_ratios: dict
    sentiment_score: float
    charts: list
    summary: str
    final_report: dict


async def run_analysis_flow(ticker: str) -> dict:
    state: AnalysisState = {
        "ticker": ticker,
        "price_data": {},
        "financial_data": {},
        "news_articles": [],
        "technical_indicators": {},
        "financial_ratios": {},
        "sentiment_score": 0.0,
        "charts": [],
        "summary": "",
        "final_report": {},
    }

    await data_collection.collect_all(state)

    await asyncio.gather(
        technical_analysis.run(state),
        financial_analysis.run(state),
        sentiment_analysis.run(state),
    )

    await report_generator.run(state)

    return state["final_report"]
