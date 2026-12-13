import os
import time
from datetime import datetime
import httpx
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# Page Configuration
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="GoldMarketAnalyst-AI | Executive Terminal",
    page_icon="🪙",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_BASE_URL = os.getenv("GOLD_ANALYZER_API_URL", "http://127.0.0.1:8000")

# -----------------------------------------------------------------------------
# Custom Luxury Gold & Obsidian CSS
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {
        background: radial-gradient(circle at top right, #161b2e 0%, #0b0f19 55%, #070a12 100%);
        color: #f3f4f6;
        font-family: 'Inter', sans-serif;
    }

    /* Ensure all headings, labels, and sidebar text are crisp & visible */
    h1, h2, h3, h4, h5, h6, p, label, .stMarkdown, [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
        color: #f3f4f6 !important;
    }
    [data-testid="stSidebar"] {
        background-color: #0d1220 !important;
        border-right: 1px solid rgba(212, 175, 55, 0.2);
    }
    [data-testid="stSidebar"] * {
        color: #e5e7eb;
    }

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, rgba(212, 175, 55, 0.14) 0%, rgba(17, 24, 39, 0.85) 60%, rgba(212, 175, 55, 0.08) 100%);
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
    }
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.1rem;
        font-weight: 700;
        background: linear-gradient(90deg, #f9e29c 0%, #d4af37 50%, #f3d06b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .hero-subtitle {
        color: #9ca3af;
        font-size: 0.95rem;
        margin-top: 0.35rem;
    }

    /* Glassmorphism Metric Cards */
    .kpi-card {
        background: rgba(17, 24, 39, 0.72);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(212, 175, 55, 0.22);
        border-radius: 14px;
        padding: 1.1rem 1.25rem;
        transition: transform 0.2s ease, border-color 0.2s ease;
        height: 100%;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        border-color: rgba(212, 175, 55, 0.55);
    }
    .kpi-label {
        color: #9ca3af;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
    }
    .kpi-value {
        color: #f9fafb;
        font-size: 1.65rem;
        font-weight: 700;
        margin-top: 0.3rem;
    }
    .kpi-delta-pos {
        color: #34d399;
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 0.2rem;
    }
    .kpi-delta-neg {
        color: #f87171;
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 0.2rem;
    }
    .kpi-delta-neu {
        color: #d4af37;
        font-size: 0.85rem;
        font-weight: 500;
        margin-top: 0.2rem;
    }

    /* AI Analysis Cards */
    .ai-card {
        background: rgba(20, 26, 43, 0.78);
        border: 1px solid rgba(212, 175, 55, 0.25);
        border-left: 4px solid #d4af37;
        border-radius: 12px;
        padding: 1.1rem 1.25rem;
        margin-bottom: 0.9rem;
    }
    .ai-card-title {
        color: #f3d06b;
        font-weight: 600;
        font-size: 1.02rem;
        margin-bottom: 0.35rem;
    }
    .ai-badge {
        display: inline-block;
        background: rgba(212, 175, 55, 0.16);
        color: #f3d06b;
        border: 1px solid rgba(212, 175, 55, 0.4);
        border-radius: 999px;
        padding: 0.15rem 0.65rem;
        font-size: 0.75rem;
        font-weight: 600;
        margin-bottom: 0.45rem;
    }
    .risk-item {
        background: rgba(239, 68, 68, 0.08);
        border: 1px solid rgba(239, 68, 68, 0.28);
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.6rem;
        color: #fca5a5;
        font-size: 0.92rem;
    }
    .scenario-card {
        background: rgba(59, 130, 246, 0.08);
        border: 1px solid rgba(59, 130, 246, 0.28);
        border-radius: 10px;
        padding: 0.85rem 1rem;
        margin-bottom: 0.7rem;
    }

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(17, 24, 39, 0.6);
        padding: 0.4rem;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.06);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #9ca3af;
        font-weight: 500;
        padding: 0.5rem 1rem;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(212, 175, 55, 0.25), rgba(212, 175, 55, 0.1)) !important;
        color: #f3d06b !important;
        border: 1px solid rgba(212, 175, 55, 0.45) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Demo / Fallback Data (ensures uninterrupted presentation if API quota hits)
# -----------------------------------------------------------------------------
CURRENCY_RATES_APPROX = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 152.4,
    "AUD": 1.53,
    "CAD": 1.39,
    "CHF": 0.88,
    "INR": 84.5,
    "LKR": 295.0,
}

def get_demo_price_data(currency: str) -> dict:
    rate = CURRENCY_RATES_APPROX.get(currency, 1.0)
    base_price = 2684.50 * rate
    open_p = 2668.20 * rate
    high_p = 2692.80 * rate
    low_p = 2661.40 * rate
    prev_c = 2665.10 * rate
    change = base_price - prev_c
    change_pct = (change / prev_c) * 100
    return {
        "symbol": "XAU",
        "currency": currency,
        "price": round(base_price, 2),
        "price_gram_24k": round(base_price / 31.1034768, 2),
        "change": round(change, 2),
        "change_percent": round(change_pct, 2),
        "open_price": round(open_p, 2),
        "high_price": round(high_p, 2),
        "low_price": round(low_p, 2),
        "previous_close": round(prev_c, 2),
        "timestamp": int(time.time()),
    }

def get_demo_analysis_data(currency: str, price_data: dict) -> dict:
    return {
        "symbol": "XAU",
        "market_summary": (
            f"Gold (XAU/{currency}) is currently trading at {price_data['price']:,.2f} {currency}, "
            f"reflecting a {price_data['change_percent']:+.2f}% move from the previous close of "
            f"{price_data['previous_close']:,.2f} {currency}. Intraday price action remains within "
            f"a {price_data['low_price']:,.2f} – {price_data['high_price']:,.2f} {currency} range."
        ),
        "key_factors": [
            {
                "factor": "Intraday Price Momentum",
                "impact": "Positive" if (price_data.get("change") or 0) >= 0 else "Negative",
                "explanation": f"Spot price moved {price_data.get('change', 0):+.2f} {currency} relative to previous close.",
            },
            {
                "factor": "Session Range Expansion",
                "impact": "Moderate Volatility",
                "explanation": f"High-to-low spread of {(price_data['high_price'] - price_data['low_price']):,.2f} {currency} indicates active intraday participation.",
            },
            {
                "factor": "Open vs. Spot Positioning",
                "impact": "Supportive",
                "explanation": f"Current price trades relative to the session open of {price_data['open_price']:,.2f} {currency}.",
            },
        ],
        "insights": [
            {
                "title": "Range-Bound Stability",
                "explanation": "Price remains contained between observable intraday support and resistance levels.",
            },
            {
                "title": "24K Gram Valuation Alignment",
                "explanation": f"24K gram pricing stands at {price_data['price_gram_24k']:,.2f} {currency}/g, tracking spot troy-ounce moves.",
            },
            {
                "title": "Previous Close Reference",
                "explanation": f"Market participants are anchoring around the {price_data['previous_close']:,.2f} {currency} prior settlement.",
            },
        ],
        "risks": [
            f"Reversal toward intraday low of {price_data['low_price']:,.2f} {currency} if momentum fades.",
            f"Resistance near intraday high of {price_data['high_price']:,.2f} {currency} could cap upside.",
            "Short-term volatility spikes around session transitions.",
        ],
        "scenarios": [
            {
                "scenario": "Continuation Above Intraday High",
                "description": f"Sustained trading above {price_data['high_price']:,.2f} {currency} signals continued upward pressure.",
            },
            {
                "scenario": "Consolidation Within Session Range",
                "description": f"Sideways movement between {price_data['low_price']:,.2f} and {price_data['high_price']:,.2f} {currency}.",
            },
        ],
        "date_timestamp": int(time.time()),
    }

# -----------------------------------------------------------------------------
# API Helper Functions
# -----------------------------------------------------------------------------
def check_backend_health() -> tuple[bool, float]:
    start = time.perf_counter()
    try:
        resp = httpx.get(f"{API_BASE_URL}/health", timeout=2.5)
        latency = (time.perf_counter() - start) * 1000
        return resp.status_code == 200, round(latency, 1)
    except Exception:
        return False, 0.0

def fetch_gold_price(currency: str, demo_mode: bool) -> tuple[dict, bool]:
    if demo_mode:
        return get_demo_price_data(currency), True
    try:
        resp = httpx.get(f"{API_BASE_URL}/api/v1/gold/price", params={"currency": currency}, timeout=8.0)
        if resp.status_code == 200:
            return resp.json(), False
    except Exception:
        pass
    return get_demo_price_data(currency), True

def fetch_gold_analysis(currency: str, price_data: dict, demo_mode: bool) -> tuple[dict, bool]:
    if demo_mode:
        return get_demo_analysis_data(currency, price_data), True
    try:
        resp = httpx.get(f"{API_BASE_URL}/api/v1/analysis/gold", params={"currency": currency}, timeout=25.0)
        if resp.status_code == 200:
            return resp.json(), False
    except Exception:
        pass
    return get_demo_analysis_data(currency, price_data), True

# -----------------------------------------------------------------------------
# Sidebar
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🪙 GoldMarketAnalyst-AI")
    st.caption("Executive Precious Metals & LLM Terminal")
    st.divider()

    is_healthy, latency_ms = check_backend_health()
    if is_healthy:
        st.success(f"FastAPI Backend: Online ({latency_ms} ms)")
    else:
        st.warning("FastAPI Backend: Offline (Using Demo Fallback)")

    currency = st.selectbox(
        "Select Currency",
        options=list(CURRENCY_RATES_APPROX.keys()),
        index=0,
        help="3-letter ISO currency code for XAU spot pricing",
    )

    demo_mode = st.toggle(
        "Interactive Demo Mode",
        value=False,
        help="Use simulated market & AI data if external API keys/quotas are unavailable.",
    )

    if st.button("🔄 Refresh Market Data", use_container_width=True, type="primary"):
        st.session_state.pop("analysis_cache", None)
        st.rerun()

    st.divider()
    st.markdown("**Architecture Stack**")
    st.caption("• FastAPI + Pydantic v2\n• LangChain + OpenAI Structured Output\n• GoldAPI.io Real-Time Feed\n• Streamlit + Plotly Interactive UI")

# -----------------------------------------------------------------------------
# Fetch Live / Fallback Data
# -----------------------------------------------------------------------------
price_data, used_demo_price = fetch_gold_price(currency, demo_mode)

# -----------------------------------------------------------------------------
# Hero Banner
# -----------------------------------------------------------------------------
ts = price_data.get("timestamp")
updated_str = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S") if ts else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
mode_badge = "SIMULATED DEMO FEED" if used_demo_price else "LIVE MARKET FEED"

st.markdown(
    f"""
    <div class="hero-banner">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
            <div>
                <h1 class="hero-title">GoldMarketAnalyst-AI</h1>
                <div class="hero-subtitle">Real-Time XAU/{currency} Spot Intelligence &amp; Structured LLM Market Briefs</div>
            </div>
            <div style="text-align:right;">
                <span class="ai-badge">{mode_badge}</span><br/>
                <span style="color:#9ca3af; font-size:0.8rem;">Last Updated: {updated_str}</span>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Top KPI Row
# -----------------------------------------------------------------------------
spot = price_data.get("price", 0.0)
gram_24k = price_data.get("price_gram_24k") or (spot / 31.1034768)
change = price_data.get("change") or 0.0
change_pct = price_data.get("change_percent") or 0.0
high_p = price_data.get("high_price") or spot
low_p = price_data.get("low_price") or spot
open_p = price_data.get("open_price") or spot
prev_c = price_data.get("previous_close") or spot

delta_class = "kpi-delta-pos" if change >= 0 else "kpi-delta-neg"
delta_arrow = "▲" if change >= 0 else "▼"

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Spot Price (XAU/{currency})</div>
            <div class="kpi-value">{spot:,.2f} <span style="font-size:0.9rem;color:#d4af37;">{currency}</span></div>
            <div class="{delta_class}">{delta_arrow} {change:+,.2f} ({change_pct:+.2f}%)</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">24K Gold / Gram</div>
            <div class="kpi-value">{gram_24k:,.2f} <span style="font-size:0.9rem;color:#d4af37;">{currency}</span></div>
            <div class="kpi-delta-neu">Pure 999.9 Fineness</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Intraday Range</div>
            <div class="kpi-value">{(high_p - low_p):,.2f} <span style="font-size:0.9rem;color:#d4af37;">{currency}</span></div>
            <div class="kpi-delta-neu">L: {low_p:,.2f} — H: {high_p:,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Open / Prev Close</div>
            <div class="kpi-value">{open_p:,.2f}</div>
            <div class="kpi-delta-neu">Prev Close: {prev_c:,.2f} {currency}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<br/>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Main Interactive Tabs
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Market Overview & Charts",
    "🤖 AI Market Analyst",
    "🧮 Gold Valuation Calculator",
    "🔌 API & Architecture Inspector",
])

# --- TAB 1: Market Overview & Charts ---
with tab1:
    col_left, col_right = st.columns([1.15, 1])

    with col_left:
        st.subheader("Intraday Price Position Gauge")
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number+delta",
                value=spot,
                delta={"reference": prev_c, "increasing": {"color": "#34d399"}, "decreasing": {"color": "#f87171"}},
                number={"suffix": f" {currency}", "font": {"color": "#f9fafb", "size": 34}},
                gauge={
                    "axis": {"range": [low_p * 0.995, high_p * 1.005], "tickcolor": "#9ca3af"},
                    "bar": {"color": "#d4af37", "thickness": 0.28},
                    "bgcolor": "rgba(17, 24, 39, 0.8)",
                    "borderwidth": 1,
                    "bordercolor": "rgba(212, 175, 55, 0.3)",
                    "steps": [
                        {"range": [low_p * 0.995, open_p], "color": "rgba(248, 113, 113, 0.15)"},
                        {"range": [open_p, high_p * 1.005], "color": "rgba(52, 211, 153, 0.15)"},
                    ],
                    "threshold": {
                        "line": {"color": "#f3d06b", "width": 3},
                        "thickness": 0.8,
                        "value": prev_c,
                    },
                },
            )
        )
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#e5e7eb"},
            height=330,
            margin=dict(l=25, r=25, t=30, b=20),
        )
        st.plotly_chart(fig_gauge, width="stretch")

    with col_right:
        st.subheader("Karat Purity Valuation (Per Gram)")
        karats = [
            ("24K (99.9%)", 1.000),
            ("22K (91.6%)", 22 / 24),
            ("21K (87.5%)", 21 / 24),
            ("18K (75.0%)", 18 / 24),
            ("14K (58.3%)", 14 / 24),
        ]
        df_karat = pd.DataFrame(
            [
                {
                    "Purity": label,
                    f"Price / Gram ({currency})": round(gram_24k * ratio, 2),
                    f"Price / 10g ({currency})": round(gram_24k * ratio * 10, 2),
                }
                for label, ratio in karats
            ]
        )
        fig_bar = go.Figure(
            go.Bar(
                x=df_karat["Purity"],
                y=df_karat[f"Price / Gram ({currency})"],
                marker=dict(
                    color=["#f3d06b", "#d4af37", "#b8922a", "#9c7a1f", "#7d6116"],
                    line=dict(color="rgba(255,255,255,0.2)", width=1),
                ),
                text=df_karat[f"Price / Gram ({currency})"].apply(lambda v: f"{v:,.2f}"),
                textposition="outside",
            )
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#e5e7eb"},
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.07)"),
            height=330,
            margin=dict(l=10, r=10, t=30, b=20),
        )
        st.plotly_chart(fig_bar, width="stretch")

    st.dataframe(df_karat, width="stretch", hide_index=True)

# --- TAB 2: AI Market Analyst ---
with tab2:
    st.subheader("🤖 GoldMarketAnalyst-AI Structured Brief")
    st.caption("Powered by LangChain + OpenAI Structured Output (`GoldAnalysisResponse` Pydantic schema)")

    if st.button("✨ Generate / Refresh AI Market Analysis", type="primary"):
        with st.spinner("Analyzing live gold market data with LLM..."):
            analysis_data, used_demo_ai = fetch_gold_analysis(currency, price_data, demo_mode)
            st.session_state["analysis_cache"] = (analysis_data, used_demo_ai, currency)

    if "analysis_cache" not in st.session_state or st.session_state["analysis_cache"][2] != currency:
        with st.spinner("Loading AI Market Brief..."):
            analysis_data, used_demo_ai = fetch_gold_analysis(currency, price_data, demo_mode)
            st.session_state["analysis_cache"] = (analysis_data, used_demo_ai, currency)

    analysis_data, used_demo_ai, _ = st.session_state["analysis_cache"]

    if used_demo_ai:
        st.info("Showing simulated structured AI analysis (enable Live API with valid OpenAI & GoldAPI keys for real-time LLM generation).")

    st.markdown(
        f"""
        <div class="ai-card">
            <div class="ai-card-title">Executive Market Summary</div>
            <div style="color:#e5e7eb; line-height:1.6;">{analysis_data.get("market_summary", "")}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_f, col_i = st.columns(2)
    with col_f:
        st.markdown("#### 📌 Key Market Factors")
        for f in analysis_data.get("key_factors", []):
            st.markdown(
                f"""
                <div class="ai-card">
                    <span class="ai-badge">{f.get("impact", "Neutral")}</span>
                    <div class="ai-card-title">{f.get("factor", "")}</div>
                    <div style="color:#d1d5db; font-size:0.9rem;">{f.get("explanation", "")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with col_i:
        st.markdown("#### 💡 Observable Market Insights")
        for ins in analysis_data.get("insights", []):
            st.markdown(
                f"""
                <div class="ai-card">
                    <div class="ai-card-title">{ins.get("title", "")}</div>
                    <div style="color:#d1d5db; font-size:0.9rem;">{ins.get("explanation", "")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    col_r, col_s = st.columns(2)
    with col_r:
        st.markdown("#### ⚠️ Risk Radar")
        for r in analysis_data.get("risks", []):
            st.markdown(f'<div class="risk-item">• {r}</div>', unsafe_allow_html=True)

    with col_s:
        st.markdown("#### 🔭 Neutral Market Scenarios")
        for s in analysis_data.get("scenarios", []):
            st.markdown(
                f"""
                <div class="scenario-card">
                    <div style="color:#93c5fd; font-weight:600; margin-bottom:0.25rem;">{s.get("scenario", "")}</div>
                    <div style="color:#d1d5db; font-size:0.9rem;">{s.get("description", "")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# --- TAB 3: Gold Valuation Calculator ---
with tab3:
    st.subheader("🧮 Interactive Gold Valuation & P&L Calculator")
    calc_c1, calc_c2, calc_c3 = st.columns(3)
    with calc_c1:
        weight = st.number_input("Weight", min_value=0.1, value=10.0, step=1.0)
        unit = st.selectbox("Unit", ["Grams (g)", "Troy Ounces (oz)", "Kilograms (kg)"])
    with calc_c2:
        purity_label = st.selectbox("Purity", ["24K (99.9%)", "22K (91.6%)", "21K (87.5%)", "18K (75.0%)", "14K (58.3%)"])
        purity_map = {"24K (99.9%)": 1.0, "22K (91.6%)": 22 / 24, "21K (87.5%)": 21 / 24, "18K (75.0%)": 18 / 24, "14K (58.3%)": 14 / 24}
    with calc_c3:
        buy_price_total = st.number_input(f"Optional Purchase Cost ({currency})", min_value=0.0, value=0.0, step=50.0)

    grams_total = weight if unit == "Grams (g)" else (weight * 31.1034768 if unit == "Troy Ounces (oz)" else weight * 1000.0)
    current_val = grams_total * gram_24k * purity_map[purity_label]

    res1, res2, res3 = st.columns(3)
    res1.metric("Equivalent Pure 24K Weight", f"{grams_total * purity_map[purity_label]:,.2f} g")
    res2.metric(f"Current Market Value ({currency})", f"{current_val:,.2f} {currency}")
    if buy_price_total > 0:
        pnl = current_val - buy_price_total
        pnl_pct = (pnl / buy_price_total) * 100
        res3.metric("Unrealized P&L", f"{pnl:+,.2f} {currency}", f"{pnl_pct:+.2f}%")
    else:
        res3.metric("Unrealized P&L", "Enter purchase cost", "Optional")

# --- TAB 4: API & Architecture Inspector ---
with tab4:
    st.subheader("🔌 Live API Payload Inspector")
    st.caption(f"Backend Base URL: `{API_BASE_URL}`")
    insp1, insp2 = st.columns(2)
    with insp1:
        st.markdown("**`GET /api/v1/gold/price`**")
        st.json(price_data)
    with insp2:
        st.markdown("**`GET /api/v1/analysis/gold`**")
        st.json(analysis_data)
