# FinAgent

Python backend for financial analysis using multi-agent architecture (LangChain + LangGraph).

## Quick Start

1. Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

Edit `.env`:
```
OPENAI_API_KEY=your_openai_key
NEWSAPI_KEY=your_newsapi_key
```

2. Create virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Run the FastAPI server:

```bash
uvicorn main:app --reload
```

4. Test the endpoint:

```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The response will include structured financial analysis, technical indicators, sentiment scores, and links to generated charts saved in `static/charts/`.

## Project Structure

```
finagent/
├── agents/           # Data collection, technical, financial, sentiment, report agents
├── tools/            # Stock, financial, technical, sentiment, chart tools
├── core/             # Config loader and LangGraph orchestration
└── models/           # Pydantic schemas
```

## Architecture

5 agents run sequentially (data collection) then in parallel (technical, financial, sentiment) before report generation. Results are returned as JSON with embedded chart paths.

