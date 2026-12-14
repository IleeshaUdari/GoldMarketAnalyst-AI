# 🪙 GoldMarketAnalyst AI — XAU/USD Market Intelligence & Executive Terminal

## Real-Time Gold Commodity Analytics & LLM Financial Briefing System

An AI-powered gold market intelligence terminal that tracks live XAU/USD price action, macro commodity drivers, and volatility trends, generating structured executive briefings through a custom dark-gold Streamlit dashboard.

The system combines:

- Modular backend API developed using Python and FastAPI (`app/`)
- Financial market reasoning & executive brief generation powered by LangChain & LLMs
- Custom dark-gold executive terminal UI built with Streamlit (`frontend/`, `.streamlit/`)

---

# 📌 Project Overview

Gold (XAU/USD) markets react rapidly to macroeconomic shifts and trading sessions due to:

- Intraday spot price fluctuations and session volatility
- US Dollar (DXY) movements, inflation expectations, and interest rate sentiment
- Safe-haven demand and geopolitical developments
- Technical support, resistance, and momentum shifts

This system monitors live XAU/USD market metrics and transforms raw price movements into structured executive financial intelligence.

The intelligence brief is generated using:

- Real-time XAU/USD market data feeds (`app/`)
- Structured financial prompt orchestration with LangChain
- Macro & technical trend evaluation pipelines
- Custom dark-gold Streamlit executive dashboard (`frontend/`)

---

# 🎯 Project Objectives

The objectives of this system are:

- Monitor real-time XAU/USD spot price movements and market metrics
- Generate structured LLM executive briefings for gold traders and analysts
- Provide a refined, dark-gold financial terminal interface
- Reduce manual cross-checking of spot prices and macro drivers
- Deliver clear, actionable market sentiment and risk summaries

---

# 🧠 AI & Backend Architecture

## Core Intelligence Engine

### FastAPI + LangChain Financial Reasoning

The system uses a clean separation between backend services (`app/`) and frontend presentation (`frontend/`) because:

- Isolates live commodity data fetching and LLM inference inside `app/`
- Keeps UI styling, theme configuration (`.streamlit/`), and terminal widgets modular inside `frontend/`
- Ensures fast API response turnaround and easy integration of additional commodity feeds
- Supports structured executive formatting for consistent market briefs

---

# 🔍 Market Data & Intelligence Pipeline

The terminal processes XAU/USD market data across multiple analytical layers.

## Live XAU/USD Market Metrics

Includes:

- Current XAU/USD Spot Price
- Intraday Price Change & Percentage Shift
- Session High & Low Range
- Market Momentum & Volatility Indicators

---

## Executive AI Market Briefing

Raw commodity figures are synthesized into structured financial insights:

- Market Trend & Price Action Summary
- Key Macroeconomic & Safe-Haven Drivers
- Support / Resistance & Volatility Context
- Short-Term Outlook & Risk Considerations

---

## Data Reliability & Prompt Grounding

The intelligence pipeline maintains analytical accuracy by:

- Grounding LLM commentary directly in live XAU/USD market snapshots
- Handling API rate limits and missing fields gracefully in `app/`
- Separating backend analytics (`app/`) from frontend rendering (`frontend/`)

---

# 🏗 System Architecture

```text
User
 ↓
Dark-Gold Streamlit Executive Terminal (frontend/)
 ↓
FastAPI Backend Service (app/)
 ↓
Live XAU/USD Commodity Market Feed
 ↓
Market Metric & Trend Processing
 ↓
LangChain Financial Reasoning Pipeline
 ↓
Structured Executive Gold Market Briefing
```

---

# 🖥 User Interface (Streamlit)

The frontend terminal was developed using:

## Streamlit (Custom Dark-Gold Theme)

The UI provides an executive financial terminal experience tailored for gold market analysis.

Users can:

- Monitor live XAU/USD spot prices and intraday range indicators
- View market momentum and volatility metrics at a glance
- Generate on-demand AI executive market briefings
- Read structured macro and technical takeaways in a dark-gold themed interface

---

# ✨ UI Features

## Market Overview Panel

The user can inspect:

- Live XAU/USD spot price card
- 24h / intraday high-low range & percentage change
- Market status and session indicators
- One-click AI Executive Analysis trigger

---

## Intelligence Generation Process

The application:

1. Loads the dark-gold executive terminal UI (`frontend/` + `.streamlit/`)
2. Requests live XAU/USD data from the FastAPI backend (`app/`)
3. Processes spot price action and intraday metrics
4. Runs LangChain financial analysis prompts
5. Displays the structured executive market briefing in the terminal

---

## Output

The application displays:

- Real-time XAU/USD price performance
- Executive market trend summary
- Macro & technical market drivers
- Volatility and risk outlook

---

# 🛠 Technology Stack

## Programming

- Python

## Backend & API

- FastAPI (`app/`)
- Uvicorn

## AI & Financial Reasoning

- LangChain
- LLM API

## Frontend & Styling

- Streamlit (`frontend/`)
- Custom Dark-Gold Theme Configuration (`.streamlit/`)

## Configuration & Development Tools

- Environment Variables (`.env.example`)
- Visual Studio Code

---

# 📂 Project Structure

```text
GoldMarketAnalyst-AI/
│
├── .streamlit/
│     Dark-gold Streamlit theme configuration & UI polish
│
├── app/
│     FastAPI backend services, XAU/USD data fetching & LangChain engine
│
├── frontend/
│     Streamlit executive terminal UI components & dashboard layout
│
├── .env.example
│     Environment variable template for API keys
│
├── requirements.txt
│     Project dependencies
│
└── README.md
```

---

# ⚙ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

## 2. Configure environment variables

Copy `.env.example` to `.env` and add your LLM and market data API keys:

```bash
cp .env.example .env
```

---

# ▶ Run Application

## Step 1: Start the FastAPI backend

```bash
uvicorn app.main:app --reload
```

*(Note: If your FastAPI entry file inside `app/` has a different filename, update `app.main:app` accordingly.)*

## Step 2: Start the Streamlit frontend

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

---

# 🔄 System Workflow

```text
Live XAU/USD Spot Data
        ↓
FastAPI Backend Ingestion (app/)
        ↓
Price & Volatility Metric Extraction
        ↓
LangChain Financial Reasoning
        ↓
Structured Executive Intelligence
        ↓
Dark-Gold Streamlit Terminal (frontend/)
```

---

# 📊 System Evaluation

The terminal performance is evaluated using:

## Briefing Clarity & Structure

Ensures executive summaries deliver concise, well-organized financial insights.

---

## Data Synchronization Latency

Measures real-time turnaround from XAU/USD price fetch to terminal display.

---

## Market Context Grounding

Verifies that AI commentary aligns accurately with current XAU/USD price movements.

---

# 🌐 Repository Visibility

This is a **Public Repository**.

The source code, FastAPI backend (`app/`), dark-gold Streamlit frontend (`frontend/`), and theme configurations are open for portfolio review and demonstration.

---

# 🚀 Future Improvements

Future upgrades:

- Interactive XAU/USD candlestick charts with technical overlays (EMA, RSI, Bollinger Bands)
- Real-time DXY (US Dollar Index) & US Treasury Yield correlation tracking
- Automated economic calendar alerts (CPI, FOMC, NFP events)
- Multi-timeframe AI outlook (Scalping, Intraday, Swing)
- Cloud deployment with Docker
- Watchlist & custom price alert notifications

---

# 👨‍💻 Developed By

 FastAPI + LangChain + Dark-Gold Streamlit Terminal Built ❤️ by <a href="https://github.com/IleeshaUdari"><strong>M.G.Ileesha Udari Sasmitha</strong></a>
````[cite: 9]
