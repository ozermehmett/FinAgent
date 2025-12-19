from typing import List, Dict, Any
import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")


def analyze_news_headlines(headlines: List[str]) -> List[Dict[str, Any]]:
    # Use OpenAI to classify sentiment for each headline (minimal prompt)
    results = []
    if not headlines:
        return results
    for h in headlines:
        # Minimal implementation: ask for polarity only
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": f"Classify sentiment of this headline as positive/neutral/negative and a score 0-100: {h}"}],
            max_tokens=60,
        )
        text = resp.choices[0].message.content.strip()
        results.append({"headline": h, "analysis": text})
    return results


def calculate_overall_sentiment(analyses: List[Dict[str, Any]]) -> float:
    # Very naive: look for numbers in analysis
    scores = []
    for a in analyses:
        content = a.get("analysis", "")
        # try to extract a number
        import re

        m = re.search(r"(\d{1,3})(?:\.?\d*)", content)
        if m:
            scores.append(min(100, max(0, int(m.group(1)))))
    if not scores:
        return 50.0
    return sum(scores) / len(scores)


def extract_key_themes(headlines: List[str]) -> List[str]:
    # Minimal: return most common words (stopwords skipped)
    from collections import Counter

    stop = {"the", "a", "an", "and", "of", "in", "on", "for", "to", "with"}
    cnt = Counter()
    for h in headlines:
        for w in h.lower().split():
            w = ''.join(ch for ch in w if ch.isalnum())
            if w and w not in stop:
                cnt[w] += 1
    return [w for w, _ in cnt.most_common(5)]
