# FinAgent

Python backend for financial analysis using multi-agent architecture (LangChain + LangGraph).

## Quick Start

### Option 1: Docker Compose (Recommended)

1. Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

Edit `.env`:
```
OPENAI_API_KEY=your_openai_key
NEWSAPI_KEY=your_newsapi_key
```

2. Build and run with Docker Compose:

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`

3. Stop the service:

```bash
docker compose down
```

### Option 2: Local Development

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

## Testing

```bash
curl -X POST http://localhost:8000/analyze \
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

## Docker Commands

```bash
# Build and start
docker compose up --build

# Run in background
docker compose up -d

# View logs
docker compose logs -f

# Stop
docker compose down

# Rebuild after code changes
docker compose up --build --force-recreate
```


## Project Structure

```
finagent/
├── agents/           # Data collection, technical, financial, sentiment, report agents
├── tools/            # Stock, financial, technical, sentiment, chart tools
├── core/             # Config loader and LangGraph orchestration
└── models/           # Pydantic schemas
```

## Docker Commands

```bash
# Build and start
docker compose up --build

# Run in background
docker compose up -d

# View logs
docker compose logs -f

# Stop
docker compose down

# Rebuild after code changes
docker compose up --build --force-recreate
```

## Architecture

```mermaid
graph TD
    Start([User Request]) --> DC
    DC["Data Collection Agent<br/>yfinance, NewsAPI"]
    DC --> Branch{Orchestrator}

    subgraph Analysis_Agents [Parallel Analysis]
        Branch --> Tech["Technical Agent<br/>RSI, MACD, Bollinger, Trend"]
        Branch --> Fin["Financial Agent<br/>Valuation, Profitability, Liquidity"]
        Branch --> Sent["Sentiment Agent<br/>GPT-4o-mini, Key Themes"]
    end

    Tech --> Rep
    Fin  --> Rep
    Sent --> Rep

    Rep["Report Generator Agent<br/>mplfinance, GPT-4o-mini"]
    Rep --> End[/Final Analysis JSON + Charts/]
```
