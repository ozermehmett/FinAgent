from typing import Dict, Any
from finagent.tools import sentiment_tools


async def run(state: Dict[str, Any]):
    articles = state.get("news_articles", [])
    headlines = [a.get("title") for a in articles if a.get("title")]
    analyses = sentiment_tools.analyze_news_headlines(headlines)
    score = sentiment_tools.calculate_overall_sentiment(analyses)
    themes = sentiment_tools.extract_key_themes(headlines)
    state["sentiment_score"] = score
    state["sentiment"] = {"score": score, "themes": themes, "analyses": analyses}
