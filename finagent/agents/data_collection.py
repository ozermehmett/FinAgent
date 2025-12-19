from typing import Dict, Any
from finagent.tools import stock_tools
from newsapi import NewsApiClient
from finagent.core.config import settings


async def collect_all(state: Dict[str, Any]):
    ticker = state["ticker"]
    price = stock_tools.get_stock_data(ticker, period=settings.DEFAULT_PRICE_PERIOD)
    state["price_data"] = price

    financials = stock_tools.get_financial_statements(ticker)
    state["financial_data"] = financials

    info = stock_tools.get_company_info(ticker)
    state.setdefault("company_info", {}).update(info)

    articles = []
    if settings.NEWSAPI_KEY:
        client = NewsApiClient(api_key=settings.NEWSAPI_KEY)
        res = client.get_everything(q=ticker, language="en", page_size=20)
        for a in res.get("articles", []):
            articles.append({"title": a.get("title"), "url": a.get("url"), "publishedAt": a.get("publishedAt")})
    state["news_articles"] = articles
