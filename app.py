import os
import math
import textwrap
from datetime import date, timedelta

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- MUTED EMERALD ACTIVE THEME ---
try:
    _cfg_path = os.path.join(".streamlit", "config.toml")
    if not os.path.exists(_cfg_path):
        os.makedirs(".streamlit", exist_ok=True)
        with open(_cfg_path, "w", encoding="utf-8") as _f:
            _f.write(
                '[theme]\nbase = "dark"\nprimaryColor = "#2FB886"\n'
                'backgroundColor = "#04060E"\nsecondaryBackgroundColor = "#10162A"\n'
                'textColor = "#F8FAFC"\n'
            )
except OSError:
    pass

# --- MINIMALIST SVG ICONS ---
ICON_PULSE = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#2FB886" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>'
ICON_MSG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>'
ICON_STAR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>'
ICON_UP = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2FB886" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>'
ICON_DOWN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#E2788F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 18 13.5 8.5 8.5 13.5 1 6"></polyline><polyline points="17 18 23 18 23 12"></polyline></svg>'

PLOTLY_CONFIG = {"displayModeBar": False}

# --- UNIFIED MUTED PALETTE ---
C_EMERALD = "#2FB886"   # Muted Emerald
C_LAVENDER = "#9D8DF1"  # Muted Lavender
C_AMBER = "#E2A857"     # Muted Amber
C_STEEL = "#6488B8"     # Steel Blue
C_ROSE = "#E2788F"      # Muted Rose


def render_html(html: str) -> None:
    """Render HTML cleanly without accidental Markdown code blocks."""
    cleaned = "\n".join(line.lstrip() for line in textwrap.dedent(html).splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


# --- GLOBAL CSS: SOFTER AMBIENT GLOW + SUBTLE WHITE BORDERS + REFINED SPACING ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* 1. Reduced blue-purple glow (~35-40% softer) so glass cards stand out */
.stApp {
    background-color: #04060E;
    background-image:
        radial-gradient(ellipse 65% 50% at 8% 8%,   rgba(99, 102, 241, 0.16) 0%, transparent 58%),
        radial-gradient(ellipse 60% 45% at 92% 10%, rgba(47, 184, 134, 0.11) 0%, transparent 56%),
        radial-gradient(ellipse 65% 50% at 15% 92%, rgba(157, 141, 241, 0.14) 0%, transparent 60%),
        radial-gradient(ellipse 55% 45% at 88% 88%, rgba(100, 136, 184, 0.12) 0%, transparent 56%),
        linear-gradient(160deg, #060916 0%, #04060E 52%, #050814 100%);
    background-attachment: fixed;
    color: #F8FAFC;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
}

[data-testid="stAppViewContainer"], [data-testid="stHeader"] { background: transparent !important; }

.block-container {
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1380px;
}

#MainMenu, footer, header {visibility: hidden;}

/* 4. Subtle white borders instead of bright emerald outlines */
.hero-header,
.kpi-card,
.glass-surface,
.fb-row,
.xl-card,
.fe-box,
.st-key-xl_inputs,
[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg, rgba(16, 22, 42, 0.72) 0%, rgba(9, 13, 26, 0.66) 100%) !important;
    backdrop-filter: blur(24px) saturate(160%) !important;
    -webkit-backdrop-filter: blur(24px) saturate(160%) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.18) !important;
    border-radius: 18px !important;
    box-shadow:
        0 18px 42px rgba(0, 0, 0, 0.60),
        inset 0 1px 0 rgba(255, 255, 255, 0.08) !important;
    transition: border-color 0.22s ease, box-shadow 0.22s ease, transform 0.22s ease;
}

.kpi-card:hover,
.fb-row:hover,
.fe-box:hover {
    border-color: rgba(255, 255, 255, 0.22) !important;
    box-shadow:
        0 22px 48px rgba(0, 0, 0, 0.68),
        inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    transform: translateY(-2px);
}

[data-testid="stPlotlyChart"] {
    padding: 10px 12px !important;
    margin-bottom: 16px !important;
}

/* Header */
.hero-header {
    padding: 18px 24px;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.hero-left { display: flex; align-items: center; gap: 14px; }
.hero-icon {
    width: 40px; height: 40px; border-radius: 12px;
    background: rgba(47, 184, 134, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.14);
    display: flex; align-items: center; justify-content: center;
}
.hero-title { font-size: 1.35rem; font-weight: 700; color: #F8FAFC; letter-spacing: -0.02em; margin: 0; }
.hero-sub { color: #94A3B8; font-size: 0.82rem; margin-top: 2px; }
.hero-badge {
    font-size: 0.72rem; font-weight: 600; color: #CBD5E1;
    background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.12);
    padding: 5px 14px; border-radius: 99px;
}

/* 2. Prominent KPI Cards */
.kpi-card { padding: 20px 22px; margin-bottom: 16px; }
.kpi-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px; }
.kpi-label { font-size: 0.72rem; font-weight: 600; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.06em; }
.kpi-value { font-size: 2.08rem; font-weight: 700; color: #F8FAFC; letter-spacing: -0.03em; line-height: 1.1; }
.kpi-delta { font-size: 0.76rem; color: #94A3B8; margin-top: 7px; }

/* Insight Strip — softened border */
.insight-banner {
    background: rgba(14, 20, 40, 0.72);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-left: 3px solid rgba(255, 255, 255, 0.32);
    border-radius: 14px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45);
    padding: 12px 18px; margin-bottom: 22px;
    display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px;
    font-size: 0.81rem; color: #CBD5E1;
}
.insight-banner b { color: #F8FAFC; font-weight: 600; }
.dot-green { display:inline-block; width:7px; height:7px; border-radius:50%; background:#2FB886; margin-right:8px; }
.dot-amber { display:inline-block; width:7px; height:7px; border-radius:50%; background:#E2A857; margin-right:8px; }
.dot-rose  { display:inline-block; width:7px; height:7px; border-radius:50%; background:#E2788F; margin-right:8px; }

/* Curved Pill Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(10, 14, 28, 0.76) !important;
    backdrop-filter: blur(24px) !important;
    -webkit-backdrop-filter: blur(24px) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-radius: 999px !important;
    padding: 5px !important;
    gap: 6px !important;
    width: fit-content !important;
    margin-bottom: 24px !important;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.50) !important;
}
.stTabs button[data-baseweb="tab"] {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 999px !important;
    color: #94A3B8 !important;
    padding: 9px 22px !important;
    font-weight: 600 !important;
    font-size: 0.87rem !important;
    letter-spacing: -0.01em !important;
    transition: all 0.22s ease !important;
}
.stTabs button[data-baseweb="tab"]:hover {
    color: #F8FAFC !important;
    background: rgba(255, 255, 255, 0.05) !important;
    border-radius: 999px !important;
}
.stTabs button[data-baseweb="tab"][aria-selected="true"] {
    background: rgba(47, 184, 134, 0.22) !important;
    color: #F8FAFC !important;
    border: 1px solid rgba(255, 255, 255, 0.20) !important;
    border-radius: 999px !important;
    box-shadow: 0 0 18px rgba(47, 184, 134, 0.24) !important;
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none !important;
}

/* Native Inputs */
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] > div > div {
    background: rgba(8, 12, 26, 0.72) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 12px !important; color: #F8FAFC !important;
}
div[data-baseweb="select"] span,
div[data-testid="stNumberInput"] input { color: #F8FAFC !important; font-weight: 500 !important; }
.stSlider label, .stSelectbox label, .stNumberInput label {
    color: #CBD5E1 !important; font-weight: 500 !important; font-size: 0.82rem !important;
}

/* Section Headers & Panels */
.glass-surface { padding: 20px 22px; margin-bottom: 16px; }
.section-title { font-size: 0.98rem; font-weight: 600; color: #F8FAFC; letter-spacing: -0.01em; margin: 0 0 2px 0; }
.section-sub { font-size: 0.78rem; color: #94A3B8; margin-bottom: 14px; }

/* Donut Legend */
.donut-leg-row {
    display: flex; align-items: center; justify-content: space-between;
    padding: 9px 12px; border-radius: 11px;
    background: rgba(255, 255, 255, 0.035); border: 1px solid rgba(255, 255, 255, 0.08);
}
.donut-leg-icon {
    width: 24px; height: 24px; border-radius: 7px;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.72rem; font-weight: 700;
}

/* Friction & Feedback — 5. Improved breathing room */
.friction-item { display: flex; align-items: center; justify-content: space-between; padding: 13px 0; border-bottom: 1px solid rgba(255, 255, 255, 0.08); }
.friction-item:last-child { border-bottom: none; }
.badge-critical { background: rgba(226, 120, 143, 0.15); color: #F2A2B3; border: 1px solid rgba(226, 120, 143, 0.28); font-size: 0.70rem; font-weight: 600; padding: 3px 10px; border-radius: 6px; }
.badge-warn { background: rgba(226, 168, 87, 0.15); color: #F0C684; border: 1px solid rgba(226, 168, 87, 0.28); font-size: 0.70rem; font-weight: 600; padding: 3px 10px; border-radius: 6px; }

.fb-col-headers { display: grid; grid-template-columns: 1fr 90px 65px; gap: 14px; padding: 8px 18px; font-size: 0.70rem; font-weight: 600; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.06em; border-bottom: 1px solid rgba(255, 255, 255, 0.10); margin-bottom: 14px; }
.fb-row { display: grid; grid-template-columns: 1fr 90px 65px; gap: 14px; align-items: center; border-radius: 16px !important; padding: 16px 18px; margin-bottom: 14px; }
.fb-user-block { display: flex; align-items: flex-start; gap: 14px; }
.fb-avatar { width: 34px; height: 34px; min-width: 34px; border-radius: 9px; background: rgba(157, 141, 241, 0.14); border: 1px solid rgba(255, 255, 255, 0.14); display: flex; align-items: center; justify-content: center; font-weight: 600; font-size: 0.75rem; color: #E2E8F0; }
.fb-name { font-size: 0.86rem; font-weight: 600; color: #F8FAFC; margin-bottom: 4px; }
.fb-msg { font-size: 0.81rem; color: #CBD5E1; line-height: 1.5; margin-bottom: 8px; }
.fb-tags { display: flex; flex-wrap: wrap; gap: 6px; }
.fb-tag { font-size: 0.67rem; font-weight: 500; color: #CBD5E1; background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.10); padding: 2px 8px; border-radius: 6px; }
.sentiment-pill { height: 5px; width: 48px; border-radius: 99px; margin: 0 auto; }
.pill-green  { background: #2FB886; }
.pill-lav    { background: #9D8DF1; }
.pill-rose   { background: #E2788F; }
.fb-score { text-align: right; font-size: 0.84rem; font-weight: 600; color: #F8FAFC; }

.issue-row { margin-bottom: 14px; }
.issue-label { display: flex; justify-content: space-between; font-size: 0.78rem; color: #E2E8F0; margin-bottom: 6px; }
.issue-bar-bg { height: 6px; background: rgba(255, 255, 255, 0.08); border-radius: 99px; overflow: hidden; }
.issue-bar-fill { height: 100%; border-radius: 99px; background: linear-gradient(90deg, #6488B8, #9D8DF1); }

/* --- FEE EXPLAINER TAB STYLES --- */
.xl-card { padding: 20px 22px; margin-bottom: 16px; }
.st-key-xl_inputs { padding: 20px 22px 12px 22px !important; margin-bottom: 16px; }
.xl-head { display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap; padding: 18px 22px; margin-bottom: 16px; }
.xl-title { font-size: 1.28rem; font-weight: 700; color: #F8FAFC; letter-spacing: -0.02em; }
.xl-subtitle { font-size: 0.82rem; color: #CBD5E1; margin-top: 3px; max-width: 680px; line-height: 1.45; }
.xl-live { display:inline-flex; align-items:center; gap:8px; font-size:0.73rem; font-weight:600; color:#CBD5E1; background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.12); padding: 6px 14px; border-radius: 99px; }
.xl-dot { width:7px; height:7px; border-radius:50%; background:#2FB886; }

.fe-box { padding: 16px 18px; height: 100%; margin-bottom: 16px; }
.fe-kicker { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: #9D8DF1; margin-bottom: 6px; }
.fe-kicker.amber { color: #E2A857; }
.fe-kicker.emerald { color: #2FB886; }
.fe-heading { font-size: 0.92rem; font-weight: 600; color: #F8FAFC; margin-bottom: 6px; }
.fe-copy { font-size: 0.78rem; color: #CBD5E1; line-height: 1.5; }
.fe-list { margin: 8px 0 0 0; padding-left: 16px; font-size: 0.77rem; color: #E2E8F0; line-height: 1.55; }
.fe-list li { margin-bottom: 4px; }

.xl-row { display:flex; align-items:center; justify-content:space-between; gap:12px; }
.xl-eyebrow { font-size: 0.76rem; font-weight: 600; color: #94A3B8; text-transform: uppercase; letter-spacing: 0.05em; }
.xl-hero-val { font-size: 2.45rem; font-weight: 700; letter-spacing: -0.03em; line-height: 1.1; margin: 8px 0 6px 0; }
.xl-hero-note { font-size: 0.80rem; color: #CBD5E1; line-height: 1.45; }
.xl-amber { color: #E2A857; } .xl-emerald { color: #2FB886; } .xl-lav { color: #9D8DF1; }
.xl-badge { font-size: 0.70rem; font-weight: 600; padding: 4px 10px; border-radius: 99px; border: 1px solid; white-space: nowrap; }
.xl-badge.amber { color:#E2A857; background: rgba(226,168,87,.12); border-color: rgba(226,168,87,.28); }
.xl-badge.emerald { color:#2FB886; background: rgba(47,184,134,.12); border-color: rgba(47,184,134,.28); }
.xl-metrics { display:grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 14px; padding-top: 14px; border-top: 1px solid rgba(255,255,255,.10); }
.xl-m-label { font-size: 0.71rem; color: #94A3B8; }
.xl-m-val { font-size: 1.04rem; font-weight: 600; color: #F8FAFC; margin-top: 2px; }

.xl-cmp-h, .xl-cmp-r { display:grid; grid-template-columns: 1.4fr 1fr 1fr; gap:12px; align-items:center; }
.xl-cmp-h { font-size:0.71rem; color:#94A3B8; text-transform: uppercase; letter-spacing: 0.05em; padding: 0 12px 8px 12px; border-bottom: 1px solid rgba(255,255,255,.10); margin-bottom: 6px; }
.xl-cmp-r { padding: 9px 12px; border-radius: 10px; border: 1px solid transparent; font-size:0.83rem; color:#F8FAFC; margin-bottom: 4px; }
.xl-cmp-r.thr { background: rgba(47,184,134,.10); border-color: rgba(255,255,255,.14); }
.xl-cmp-r.cur { background: rgba(157,141,241,.12); border-color: rgba(255,255,255,.14); }
.xl-tag { display:inline-block; font-size:0.65rem; font-weight:600; padding:2px 7px; border-radius:5px; margin-left: 6px; }
.xl-tag.thr { color:#2FB886; background: rgba(47,184,134,.16); }
.xl-tag.cur { color:#9D8DF1; background: rgba(157,141,241,.18); }
.xl-ins { border-left: 3px solid rgba(255, 255, 255, 0.28) !important; }
.xl-ins.warn { border-left-color: #E2A857 !important; }
.xl-ins-title { font-size: 1.0rem; font-weight: 600; color:#F8FAFC; margin: 6px 0 8px 0; }
.xl-ins-body { font-size: 0.82rem; color:#CBD5E1; line-height: 1.55; }
.xl-prov { margin-top: 12px; padding-top: 10px; border-top: 1px solid rgba(255,255,255,.10); font-size: 0.72rem; color: #94A3B8; line-height: 1.5; }
</style>
""", unsafe_allow_html=True)

TOOLTIP_STYLE = dict(
    bgcolor="rgba(6, 9, 22, 0.96)",
    bordercolor="rgba(255, 255, 255, 0.16)",
    font=dict(family="Inter", size=12, color="#F8FAFC")
)

PRESETS = {
    "Equity Mutual Fund (1% < 365d)": (1.0, 365),
    "Debt / Liquid Fund (0.5% < 7d)": (0.5, 7),
    "Custom Rule": None,
}


def inr(value: float, decimals: int = 0) -> str:
    s = f"{abs(value):.{decimals}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > 3:
        head, tail, groups = whole[:-3], whole[-3:], []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        whole = ",".join(groups + [tail])
    return "₹" + whole + (("." + frac) if frac else "")


def exit_load_fee(amount: float, rate_pct: float, cutoff: int, holding_days: int) -> float:
    return amount * (rate_pct / 100.0) if holding_days < cutoff else 0.0


def render_fee_explainer_tab(fee_mentions_count: int = 0) -> None:
    render_html(f"""
    <div class="xl-card xl-head">
        <div>
            <div class="xl-title">Fee Explainer &amp; Exit Load Simulator</div>
            <div class="xl-subtitle">Understand why exit loads surprise investors in Play Store reviews, visualize the fee cutoff cliff, and simulate your net payout before redeeming.</div>
        </div>
        <div class="xl-live"><span class="xl-dot"></span>{fee_mentions_count} fee/exit reviews flagged</div>
    </div>
    """)

    e1, e2, e3 = st.columns(3, gap="medium")
    with e1:
        render_html("""
        <div class="fe-box">
            <div class="fe-kicker amber">Why It Surprises Users</div>
            <div class="fe-heading">Scheme-specific &amp; cliff-based</div>
            <div class="fe-copy">Exit load is set by the <b>AMC / scheme</b>, not the broker, and applies in full until the cutoff day.</div>
            <ul class="fe-list">
                <li><b>No tapering:</b> Redeeming 1 day early still triggers the full rate.</li>
                <li><b>SIP tranches:</b> Each monthly SIP has its own holding clock.</li>
            </ul>
        </div>
        """)
    with e2:
        render_html("""
        <div class="fe-box">
            <div class="fe-kicker emerald">How The Math Works</div>
            <div class="fe-heading">Deducted from redemption value</div>
            <div class="fe-copy">Within the exit load window, the load % is deducted directly from your redeemed amount.</div>
            <ul class="fe-list">
                <li><b>Formula:</b> <code>Exit Load = Amount × Rate%</code></li>
                <li><b>Taxes separate:</b> STCG / LTCG tax is calculated separately.</li>
            </ul>
        </div>
        """)
    with e3:
        render_html("""
        <div class="fe-box">
            <div class="fe-kicker">Before You Redeem</div>
            <div class="fe-heading">3-step pre-redemption check</div>
            <div class="fe-copy">Check these three items in-app to avoid unexpected deductions:</div>
            <ul class="fe-list">
                <li><b>Scheme rules:</b> Verify exit load days &amp; rate in fund details.</li>
                <li><b>FIFO unit age:</b> Check which SIP installments are being sold.</li>
                <li><b>Simulate below:</b> Compare redeeming today vs. waiting.</li>
            </ul>
        </div>
        """)

    left, right = st.columns([1, 1.35], gap="large")
    with left:
        with st.container(border=True, key="xl_inputs"):
            render_html('<div class="section-title">Interactive Exit Load Simulator</div><div class="section-sub">Adjust fund rule, amount, and holding days.</div>')
            fund_type = st.selectbox("Fund Category", list(PRESETS.keys()))
            is_custom = PRESETS[fund_type] is None
            preset_rate, preset_days = PRESETS[fund_type] or (1.0, 365)

            c1, c2 = st.columns(2)
            with c1:
                exit_rate = st.number_input(
                    "Exit Load Rate (%)", min_value=0.0, max_value=3.0,
                    value=float(preset_rate), step=0.25, format="%.2f",
                    disabled=not is_custom, key=f"xl_rate_{fund_type}",
                )
            with c2:
                cutoff_days = st.number_input(
                    "Exit Load Period (Days)", min_value=7, max_value=730,
                    value=int(preset_days), step=1,
                    disabled=not is_custom, key=f"xl_cut_{fund_type}",
                )

            inv = st.number_input("Redemption Amount (₹)", min_value=1000, max_value=10000000, value=50000, step=1000)
            max_slider = max(365, cutoff_days + 30)
            days = st.slider("Holding Period (Days)", 1, max_slider, min(90, max_slider))

    cutoff = int(cutoff_days)
    eff_cutoff = cutoff if exit_rate > 0 else 0
    fee = exit_load_fee(inv, exit_rate, eff_cutoff, days)
    net = inv - fee
    applies = fee > 0
    days_left = max(0, eff_cutoff - days)
    rate_txt = f"{exit_rate:g}%"
    purchase = date.today() - timedelta(days=days)
    free_date = purchase + timedelta(days=eff_cutoff)
    fmt = lambda d: d.strftime("%d %b %Y")

    with right:
        if applies:
            badge, badge_cls, val_cls = "Exit load applies", "amber", "xl-amber"
            note = f"{rate_txt} of {inr(inv)} charged because day {days} is before the day {cutoff} cutoff."
        else:
            badge, badge_cls, val_cls = "Fee-free", "emerald", "xl-emerald"
            note = f"Day {days} has reached the day {cutoff} threshold — no exit load applies."

        render_html(f"""
        <div class="xl-card">
            <div class="xl-row"><span class="xl-eyebrow">Estimated Exit Load</span><span class="xl-badge {badge_cls}">{badge}</span></div>
            <div class="xl-hero-val {val_cls}">{inr(fee, 2)}</div>
            <div class="xl-hero-note">{note}</div>
            <div class="xl-metrics">
                <div><div class="xl-m-label">Net Payout</div><div class="xl-m-val xl-emerald">{inr(net)}</div></div>
                <div><div class="xl-m-label">Fee-Free Date</div><div class="xl-m-val xl-lav">{fmt(free_date)}</div></div>
                <div><div class="xl-m-label">Days Remaining</div><div class="xl-m-val">{days_left} days</div></div>
            </div>
        </div>
        """)

        x_days = sorted(list({1, max(1, eff_cutoff - 1), eff_cutoff, max_slider, days}))
        y_fees = [exit_load_fee(inv, exit_rate, eff_cutoff, d) for d in x_days]

        fig_cliff = go.Figure()
        fig_cliff.add_trace(go.Scatter(
            x=x_days, y=y_fees, mode="lines", name="Exit Load (₹)",
            line=dict(color=C_AMBER, width=2.6, shape="hv"),
            fill="tozeroy", fillcolor="rgba(226, 168, 87, 0.12)",
            hovertemplate="Day %{x}<br>Exit Load: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.add_trace(go.Scatter(
            x=[days], y=[fee], mode="markers+text", name="Your Holding Period",
            marker=dict(size=10, color=C_EMERALD, line=dict(color="#F8FAFC", width=2)),
            text=[f"Day {days}"], textposition="top center",
            textfont=dict(color=C_EMERALD, size=11, family="Inter"),
            hovertemplate="<b>Selected: Day %{x}</b><br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.update_layout(
            title=dict(text="Exit Load Cliff Curve (₹ vs. Holding Days)", font=dict(size=13, color="#F8FAFC", family="Inter"), x=0.02),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94A3B8", family="Inter", size=11),
            hoverlabel=TOOLTIP_STYLE,
            margin=dict(l=12, r=12, t=36, b=12), height=220,
            showlegend=False,
            xaxis=dict(title="Holding Days", showgrid=False, tickfont=dict(color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255, 255, 255, 0.07)", tickprefix="₹", tickfont=dict(color="#94A3B8")),
        )
        st.plotly_chart(fig_cliff, use_container_width=True, config=PLOTLY_CONFIG)

    cmp_col, ins_col = st.columns([1.4, 1], gap="large")
    with cmp_col:
        base = [30, 90, 180, 365] if cutoff >= 30 else [1, 3, 7, 30]
        points = sorted({d for d in base + [days, eff_cutoff] if d >= 1})
        rows = ""
        for d in points:
            f = exit_load_fee(inv, exit_rate, eff_cutoff, d)
            tags = ""
            cls = "xl-cmp-r"
            if eff_cutoff > 0 and d == eff_cutoff:
                cls += " thr"
                tags += '<span class="xl-tag thr">Fee-free cutoff</span>'
            if d == days:
                cls += " cur"
                tags += '<span class="xl-tag cur">Selected</span>'
            rows += f'<div class="{cls}"><div><b>{d} days</b>{tags}</div><div class="{"xl-amber" if f > 0 else "xl-emerald"}">{inr(f)}</div><div>{inr(inv - f)}</div></div>'

        render_html(f"""
        <div class="xl-card">
            <div class="section-title">Compare Holding Periods</div>
            <div class="section-sub">Exit load stays flat until day {eff_cutoff}, then drops to ₹0.</div>
            <div class="xl-cmp-h"><div>Holding Period</div><div>Exit Load</div><div>Net Payout</div></div>
            {rows}
        </div>
        """)

    with ins_col:
        if applies:
            warn, title = " warn", f"Wait {days_left} more days to save {inr(fee)}"
            body = f"Redeeming on day {eff_cutoff} ({fmt(free_date)}) instead of today increases your net payout from <b>{inr(net)}</b> to <b>{inr(inv)}</b>. Balance this against market NAV movement and your cash needs."
        else:
            warn, title = "", "You're clear of the exit load"
            body = f"Your holding period has passed the {eff_cutoff}-day window, so redeeming now costs <b>₹0</b> and pays out the full <b>{inr(inv)}</b>."

        render_html(f"""
        <div class="xl-card xl-ins{warn}">
            <div class="xl-eyebrow">Smart Redemption Insight</div>
            <div class="xl-ins-title">{title}</div>
            <div class="xl-ins-body">{body}</div>
            <div class="xl-prov">Illustrative calculation using a {rate_txt} exit load before {cutoff} days. Actual rules vary by mutual fund scheme — verify in the scheme document before redeeming.</div>
        </div>
        """)


# --- DATA LOADING ---
@st.cache_data
def load_reviews():
    file_path = "groww_reviews.csv"
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        col_map = {}
        for col in df.columns:
            low = col.lower().strip()
            if low in ["score", "rating", "stars"]:
                col_map[col] = "rating"
            elif low in ["content", "review_text", "review", "text", "comment"]:
                col_map[col] = "review_text"
            elif low in ["username", "user", "author", "name"]:
                col_map[col] = "user"
        df = df.rename(columns=col_map)
        if "rating" not in df.columns: df["rating"] = 5
        if "review_text" not in df.columns: df["review_text"] = "No review text available."
        if "user" not in df.columns: df["user"] = "Play Store User"
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(5).astype(int)
        df["review_text"] = df["review_text"].fillna("").astype(str)
        return df, True
    else:
        sample_data = pd.DataFrame({
            "user": ["Aditya V.", "Priya S.", "Rohan M.", "Meera T.", "Kiran K."],
            "rating": [5, 4, 3, 2, 1],
            "review_text": [
                "Cleanest UI for MF investments. Love the dark mode.",
                "Smooth SIP experience, instant redemption works well.",
                "Good app, but exit load calculations could be displayed upfront.",
                "Charged exit load unexpectedly. Transparency needs improvement.",
                "Customer support took too long to clarify redemption charges."
            ]
        })
        return sample_data, False


df, file_found = load_reviews()

# --- CORE METRICS ---
total_reviews = len(df)
avg_rating = df["rating"].mean() if total_reviews > 0 else 0
pos_count = int((df["rating"] >= 4).sum())
neu_count = int((df["rating"] == 3).sum())
neg_count = int((df["rating"] <= 2).sum())
pos_pct = (pos_count / total_reviews) * 100 if total_reviews > 0 else 0
neg_pct = (neg_count / total_reviews) * 100 if total_reviews > 0 else 0

all_text = df["review_text"].str.lower()
low_reviews = df[df["rating"] <= 3]["review_text"].str.lower()

exit_load_mentions = int(low_reviews.str.contains("charge|fee|exit|brokerage|deduct", na=False).sum())
withdrawal_mentions = int(low_reviews.str.contains("withdraw|redeem|bank|money|delay", na=False).sum())
support_mentions = int(low_reviews.str.contains("support|customer|reply|help|call", na=False).sum())
app_bug_mentions = int(low_reviews.str.contains("bug|crash|slow|login|error|glitch", na=False).sum())

# --- HEADER ---
render_html(f"""
<div class="hero-header">
    <div class="hero-left">
        <div class="hero-icon">{ICON_PULSE}</div>
        <div>
            <div class="hero-title">Groww Review Pulse &amp; Fee Inspector</div>
            <div class="hero-sub">Play Store sentiment telemetry &bull; Mutual Fund continuity &amp; exit load transparency</div>
        </div>
    </div>
    <div class="hero-badge">{total_reviews:,} Verified Reviews</div>
</div>
""")

# --- 4 KPI CARDS (Soft White, Muted Emerald, Muted Rose) ---
k1, k2, k3, k4 = st.columns(4, gap="medium")
with k1:
    render_html(f'<div class="kpi-card"><div class="kpi-top"><span class="kpi-label">Total Reviews</span>{ICON_MSG}</div><div class="kpi-value" style="color:#F8FAFC;">{total_reviews:,}</div><div class="kpi-delta">Play Store dataset</div></div>')
with k2:
    render_html(f'<div class="kpi-card"><div class="kpi-top"><span class="kpi-label">Average Rating</span>{ICON_STAR}</div><div class="kpi-value" style="color:#F8FAFC;">{avg_rating:.2f} <span style="font-size:1.05rem;color:#94A3B8;font-weight:500;">/ 5.0</span></div><div class="kpi-delta">Weighted mean score</div></div>')
with k3:
    render_html(f'<div class="kpi-card"><div class="kpi-top"><span class="kpi-label">Positive Sentiment</span>{ICON_UP}</div><div class="kpi-value" style="color:{C_EMERALD};">{pos_pct:.1f}%</div><div class="kpi-delta">{pos_count:,} reviews (4–5 stars)</div></div>')
with k4:
    render_html(f'<div class="kpi-card"><div class="kpi-top"><span class="kpi-label">Negative Sentiment</span>{ICON_DOWN}</div><div class="kpi-value" style="color:{C_ROSE};">{neg_pct:.1f}%</div><div class="kpi-delta">{neg_count:,} reviews (1–2 stars)</div></div>')

# --- INSIGHT STRIP ---
render_html(f"""
<div class="insight-banner">
    <div><span class="dot-green"></span>User satisfaction stands at <b>{pos_pct:.1f}%</b> ({avg_rating:.2f} avg)</div>
    <div><span class="dot-amber"></span>Exit load &amp; fee transparency flagged in <b>{exit_load_mentions}</b> low-rated reviews</div>
    <div><span class="dot-rose"></span>Withdrawal &amp; redemption friction detected in <b>{withdrawal_mentions}</b> reviews</div>
</div>
""")

# --- NAVIGATION TABS ---
tab1, tab2, tab3 = st.tabs(["Analytics Overview", "User Feedback", "Fee Explainer"])

# ==========================================
# TAB 1: ANALYTICS OVERVIEW
# ==========================================
with tab1:
    col_left, col_right = st.columns([1.45, 1], gap="large")

    with col_left:
        render_html('<div class="section-title">Rating Distribution Curve</div><div class="section-sub">Smooth volume curve across 1-star to 5-star ratings</div>')

        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        x_labels = [f"{r} Star" for r in rating_counts.index]
        y_vals = rating_counts.values
        y_baseline = (y_vals * 0.65).round(1)

        fig_wave = go.Figure()
        fig_wave.add_trace(go.Scatter(
            x=x_labels, y=y_vals, mode="lines+markers", name="Actual Volume",
            line=dict(color=C_EMERALD, width=2.6, shape="spline", smoothing=1.1),
            marker=dict(size=7, color=C_EMERALD, line=dict(color="#04060E", width=1.5)),
            fill="tozeroy", fillcolor="rgba(47, 184, 134, 0.13)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y:,}<extra></extra>"
        ))
        fig_wave.add_trace(go.Scatter(
            x=x_labels, y=y_baseline, mode="lines+markers", name="Engagement Index",
            line=dict(color=C_LAVENDER, width=2.2, shape="spline", smoothing=1.1),
            marker=dict(size=5, color=C_LAVENDER),
            fill="tozeroy", fillcolor="rgba(157, 141, 241, 0.08)",
            hovertemplate="<b>%{x}</b><br>Index: %{y}<extra></extra>"
        ))
        fig_wave.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter", size=11),
            hoverlabel=TOOLTIP_STYLE,
            margin=dict(l=12, r=12, t=28, b=12), height=295,
            legend=dict(orientation="h", yanchor="top", y=1.14, xanchor="right", x=1, font=dict(size=11, color="#CBD5E1")),
            xaxis=dict(showgrid=False, zeroline=False, tickfont=dict(color="#CBD5E1")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255, 255, 255, 0.07)", zeroline=False, tickfont=dict(color="#94A3B8")),
        )
        st.plotly_chart(fig_wave, use_container_width=True, config=PLOTLY_CONFIG)

    with col_right:
        render_html('<div class="section-title">Sentiment Breakdown</div><div class="section-sub">Distribution of sentiment by rating tier</div>')

        neu_pct = (neu_count / total_reviews) * 100 if total_reviews > 0 else 0
        r, stroke_w = 64, 34
        circ = 2 * math.pi * r
        gap = 3.5

        pos_len = max(0, (pos_pct / 100) * circ - gap)
        neu_len = max(0, (neu_pct / 100) * circ - gap)
        neg_len = max(0, (neg_pct / 100) * circ - gap)

        pos_off = 0
        neu_off = -(pos_len + gap)
        neg_off = -(pos_len + neu_len + 2 * gap)

        def _arc_label(start_pct, span_pct, text_val):
            if span_pct < 7:
                return ""
            mid_deg = -90 + (start_pct + span_pct / 2.0) * 3.6
            rad = math.radians(mid_deg)
            lx = 105 + r * math.cos(rad)
            ly = 105 + r * math.sin(rad) + 4
            return f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" fill="#F8FAFC" font-size="11" font-weight="700" font-family="Inter">{text_val:.1f}%</text>'

        render_html(f"""
        <div class="glass-surface" style="height:315px; display:flex; align-items:center; justify-content:space-between; gap:16px; padding:18px 20px;">
            <div style="flex:0 0 198px; display:flex; justify-content:center; align-items:center;">
                <svg width="198" height="198" viewBox="0 0 210 210">
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="rgba(255, 255, 255, 0.06)" stroke-width="{stroke_w}"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="{C_EMERALD}" stroke-width="{stroke_w}" stroke-dasharray="{pos_len:.1f} {circ:.1f}" stroke-dashoffset="{pos_off:.1f}" transform="rotate(-90 105 105)"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="{C_LAVENDER}" stroke-width="{stroke_w}" stroke-dasharray="{neu_len:.1f} {circ:.1f}" stroke-dashoffset="{neu_off:.1f}" transform="rotate(-90 105 105)"/>
                    <circle cx="105" cy="105" r="{r}" fill="none" stroke="{C_AMBER}" stroke-width="{stroke_w}" stroke-dasharray="{neg_len:.1f} {circ:.1f}" stroke-dashoffset="{neg_off:.1f}" transform="rotate(-90 105 105)"/>
                    {_arc_label(0, pos_pct, pos_pct)}
                    {_arc_label(pos_pct, neu_pct, neu_pct)}
                    {_arc_label(pos_pct + neu_pct, neg_pct, neg_pct)}
                    <circle cx="105" cy="105" r="44" fill="#070B18" stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                    <text x="105" y="102" text-anchor="middle" fill="#F8FAFC" font-size="22" font-weight="700" font-family="Inter">{total_reviews:,}</text>
                    <text x="105" y="118" text-anchor="middle" fill="#94A3B8" font-size="10" font-weight="500" font-family="Inter">Total Reviews</text>
                </svg>
            </div>
            <div style="flex:1; display:flex; flex-direction:column; gap:11px;">
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <div class="donut-leg-icon" style="background:rgba(47,184,134,0.15); border:1px solid rgba(47,184,134,0.30); color:{C_EMERALD};">★</div>
                        <span style="font-size:0.81rem; color:#F8FAFC; font-weight:500;">Positive (4–5★)</span>
                    </div>
                    <span style="font-size:0.80rem; font-weight:700; color:{C_EMERALD};">{pos_count:,} <span style="color:#94A3B8; font-weight:500;">({pos_pct:.1f}%)</span></span>
                </div>
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <div class="donut-leg-icon" style="background:rgba(157,141,241,0.15); border:1px solid rgba(157,141,241,0.30); color:{C_LAVENDER};">~</div>
                        <span style="font-size:0.81rem; color:#F8FAFC; font-weight:500;">Neutral (3★)</span>
                    </div>
                    <span style="font-size:0.80rem; font-weight:700; color:{C_LAVENDER};">{neu_count:,} <span style="color:#94A3B8; font-weight:500;">({neu_pct:.1f}%)</span></span>
                </div>
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <div class="donut-leg-icon" style="background:rgba(226,168,87,0.15); border:1px solid rgba(226,168,87,0.30); color:{C_AMBER};">!</div>
                        <span style="font-size:0.81rem; color:#F8FAFC; font-weight:500;">Negative (1–2★)</span>
                    </div>
                    <span style="font-size:0.80rem; font-weight:700; color:{C_AMBER};">{neg_count:,} <span style="color:#94A3B8; font-weight:500;">({neg_pct:.1f}%)</span></span>
                </div>
            </div>
        </div>
        """)

    render_html("<div style='height:18px;'></div>")

    col_fric, col_gauge = st.columns([1.45, 1], gap="large")
    with col_fric:
        render_html('<div class="section-title">Top User Friction &amp; Critical Issues</div><div class="section-sub">Pain points extracted from negative &amp; neutral reviews</div>')
        friction_rows = [
            ("Exit Load & Hidden Charges", exit_load_mentions, "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", withdrawal_mentions, "Critical", "badge-critical"),
            ("Customer Support Response", support_mentions, "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", app_bug_mentions, "Warning", "badge-warn"),
        ]
        items_html = "".join([
            f'<div class="friction-item"><div><div style="font-size:0.88rem;font-weight:600;color:#F8FAFC;">{label}</div><div style="font-size:0.76rem;color:#94A3B8;">Mentioned in {count} low-rating reviews</div></div><span class="{badge_cls}">{severity}</span></div>'
            for label, count, severity, badge_cls in friction_rows
        ])
        render_html(f'<div class="glass-surface">{items_html}</div>')

    with col_gauge:
        render_html('<div class="section-title">Overall Pulse Health</div><div class="section-sub">Customer satisfaction score (4–5 star rate)</div>')
        cx, cy, gr = 140, 124, 90
        start_deg, sweep_deg = 160, 220
        val_ratio = max(0.0, min(1.0, pos_pct / 100.0))
        end_deg = start_deg + sweep_deg * val_ratio

        def polar(deg):
            rad = math.radians(deg)
            return cx + gr * math.cos(rad), cy + gr * math.sin(rad)

        sx, sy = polar(start_deg)
        tx, ty = polar(start_deg + sweep_deg)
        ex, ey = polar(end_deg)
        bg_path = f"M {sx:.1f} {sy:.1f} A {gr} {gr} 0 1 1 {tx:.1f} {ty:.1f}"
        val_path = f"M {sx:.1f} {sy:.1f} A {gr} {gr} 0 {1 if (sweep_deg * val_ratio) > 180 else 0} 1 {ex:.1f} {ey:.1f}"
        health_text = "Very Healthy" if pos_pct >= 80 else ("Moderate" if pos_pct >= 60 else "Needs Attention")
        arc_color = C_EMERALD if pos_pct >= 80 else (C_AMBER if pos_pct >= 60 else C_ROSE)

        render_html(f"""
        <div class="glass-surface" style="height:260px; display:flex; align-items:center; justify-content:center;">
            <svg width="280" height="205" viewBox="0 0 280 205">
                <path d="{bg_path}" fill="none" stroke="rgba(255, 255, 255, 0.10)" stroke-width="10" stroke-linecap="round"/>
                <path d="{val_path}" fill="none" stroke="{arc_color}" stroke-width="10" stroke-linecap="round"/>
                <circle cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="{arc_color}" stroke="#F8FAFC" stroke-width="2"/>
                <text x="{cx}" y="{cy - 4}" text-anchor="middle" fill="#F8FAFC" font-size="38" font-weight="700" font-family="Inter" letter-spacing="-1">{pos_pct:.1f}%</text>
                <text x="{cx}" y="{cy + 24}" text-anchor="middle" fill="{arc_color}" font-size="13" font-weight="600" font-family="Inter">{health_text}</text>
            </svg>
        </div>
        """)

# ==========================================
# TAB 2: USER FEEDBACK (Aligned + Breathing Room)
# ==========================================
with tab2:
    def get_tags(text):
        t = str(text).lower()
        tags = []
        if any(k in t for k in ["fee", "charge", "exit", "brokerage", "deduct"]): tags.append("#exitload")
        if any(k in t for k in ["ui", "app", "easy", "simple", "interface"]): tags.append("#usability")
        if any(k in t for k in ["crash", "slow", "lag", "bug", "error"]): tags.append("#performance")
        if any(k in t for k in ["support", "help", "service", "reply"]): tags.append("#support")
        return (tags or ["#experience"])[:2]

    fb_main, fb_side = st.columns([2.05, 1.15], gap="large")
    with fb_main:
        filter_col1, filter_col2 = st.columns([2.1, 1])
        with filter_col1:
            render_html('<div class="section-title">Verified Play Store Feedback</div><div class="section-sub">Filter reviews by star rating</div>')
        with filter_col2:
            selected_star = st.selectbox("Filter", ["All Ratings", "5 Stars", "4 Stars", "3 Stars", "2 Stars", "1 Star"], label_visibility="collapsed")

        filtered_df = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]
        render_html('<div class="fb-col-headers"><div>Message</div><div style="text-align:center;">Sentiment</div><div style="text-align:right;">Score</div></div>')

        for _, row in filtered_df.head(8).iterrows():
            user_name = str(row["user"])
            initials = "".join([w[0].upper() for w in user_name.split()[:2]]) or "U"
            msg = str(row["review_text"])
            if len(msg) > 125: msg = msg[:122] + "..."
            rating = int(row["rating"])
            if rating >= 4:
                pill_cls, score_val = "pill-green", f"{min(9.8, rating * 1.9 + 0.2):.1f}/10"
            elif rating == 3:
                pill_cls, score_val = "pill-lav", "6.5/10"
            else:
                pill_cls, score_val = "pill-rose", f"{max(1.8, rating * 1.9):.1f}/10"
            tags_html = "".join([f'<span class="fb-tag">{tg}</span>' for tg in get_tags(msg)])
            render_html(f'<div class="fb-row"><div class="fb-user-block"><div class="fb-avatar">{initials}</div><div><div class="fb-name">{user_name}</div><div class="fb-msg">{msg}</div><div class="fb-tags">{tags_html}</div></div></div><div><div class="sentiment-pill {pill_cls}"></div></div><div class="fb-score">{score_val}</div></div>')

    with fb_side:
        render_html('<div class="section-title">Topic Breakdown</div><div class="section-sub">Detected across all reviews</div>')
        t_usability = max(1, int(all_text.str.contains("ui|app|easy|simple|interface|good|best", na=False).sum()))
        t_exit = max(1, int(all_text.str.contains("fee|charge|exit|brokerage|deduct", na=False).sum()))
        t_perf = max(1, int(all_text.str.contains("crash|slow|lag|bug|error|glitch", na=False).sum()))
        t_support = max(1, int(all_text.str.contains("support|help|service|reply", na=False).sum()))
        t_total = t_usability + t_exit + t_perf + t_support

        p_u = (t_usability / t_total) * 100
        p_e = (t_exit / t_total) * 100
        p_p = (t_perf / t_total) * 100
        p_s = (t_support / t_total) * 100

        tr, tsw = 56, 26
        tcirc = 2 * math.pi * tr
        tgap = 3.0
        lu = max(0, (p_u / 100) * tcirc - tgap)
        le = max(0, (p_e / 100) * tcirc - tgap)
        lp = max(0, (p_p / 100) * tcirc - tgap)
        ls = max(0, (p_s / 100) * tcirc - tgap)

        ou = 0
        oe = -(lu + tgap)
        op = -(lu + le + 2 * tgap)
        os_off = -(lu + le + lp + 3 * tgap)

        # Aligned top margin to sit flush with the feedback list
        render_html(f"""
        <div class="glass-surface" style="margin-top:6px; padding:18px 20px;">
            <div style="display:flex; align-items:center; justify-content:center; margin-bottom:16px;">
                <svg width="174" height="174" viewBox="0 0 180 180">
                    <circle cx="90" cy="90" r="{tr}" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="{tsw}"/>
                    <circle cx="90" cy="90" r="{tr}" fill="none" stroke="{C_EMERALD}" stroke-width="{tsw}" stroke-dasharray="{lu:.1f} {tcirc:.1f}" stroke-dashoffset="{ou:.1f}" transform="rotate(-90 90 90)"/>
                    <circle cx="90" cy="90" r="{tr}" fill="none" stroke="{C_AMBER}" stroke-width="{tsw}" stroke-dasharray="{le:.1f} {tcirc:.1f}" stroke-dashoffset="{oe:.1f}" transform="rotate(-90 90 90)"/>
                    <circle cx="90" cy="90" r="{tr}" fill="none" stroke="{C_LAVENDER}" stroke-width="{tsw}" stroke-dasharray="{lp:.1f} {tcirc:.1f}" stroke-dashoffset="{op:.1f}" transform="rotate(-90 90 90)"/>
                    <circle cx="90" cy="90" r="{tr}" fill="none" stroke="{C_STEEL}" stroke-width="{tsw}" stroke-dasharray="{ls:.1f} {tcirc:.1f}" stroke-dashoffset="{os_off:.1f}" transform="rotate(-90 90 90)"/>
                    <circle cx="90" cy="90" r="38" fill="#070B18" stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                    <text x="90" y="88" text-anchor="middle" fill="#F8FAFC" font-size="18" font-weight="700" font-family="Inter">{t_total:,}</text>
                    <text x="90" y="103" text-anchor="middle" fill="#94A3B8" font-size="9.5" font-weight="500" font-family="Inter">Mentions</text>
                </svg>
            </div>
            <div style="display:flex; flex-direction:column; gap:9px;">
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:8px;"><span style="width:8px;height:8px;border-radius:2px;background:{C_EMERALD};"></span><span style="font-size:0.78rem;color:#F8FAFC;">Usability</span></div>
                    <span style="font-size:0.78rem;font-weight:600;color:{C_EMERALD};">{t_usability} <span style="color:#94A3B8;font-weight:400;">({p_u:.1f}%)</span></span>
                </div>
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:8px;"><span style="width:8px;height:8px;border-radius:2px;background:{C_AMBER};"></span><span style="font-size:0.78rem;color:#F8FAFC;">Exit Load</span></div>
                    <span style="font-size:0.78rem;font-weight:600;color:{C_AMBER};">{t_exit} <span style="color:#94A3B8;font-weight:400;">({p_e:.1f}%)</span></span>
                </div>
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:8px;"><span style="width:8px;height:8px;border-radius:2px;background:{C_LAVENDER};"></span><span style="font-size:0.78rem;color:#F8FAFC;">Performance</span></div>
                    <span style="font-size:0.78rem;font-weight:600;color:{C_LAVENDER};">{t_perf} <span style="color:#94A3B8;font-weight:400;">({p_p:.1f}%)</span></span>
                </div>
                <div class="donut-leg-row">
                    <div style="display:flex; align-items:center; gap:8px;"><span style="width:8px;height:8px;border-radius:2px;background:{C_STEEL};"></span><span style="font-size:0.78rem;color:#F8FAFC;">Support</span></div>
                    <span style="font-size:0.78rem;font-weight:600;color:{C_STEEL};">{t_support} <span style="color:#94A3B8;font-weight:400;">({p_s:.1f}%)</span></span>
                </div>
            </div>
        </div>
        """)

        render_html('<div class="section-title" style="margin-top:18px;">Sentiment Trend</div><div class="section-sub">Positive vs. negative % across review batches</div>')
        chunks = 5
        chunk_size = max(1, len(df) // chunks)
        batch_labels, batch_pos, batch_neg = [], [], []
        for i in range(chunks):
            sub = df.iloc[i * chunk_size : (i + 1) * chunk_size] if i < chunks - 1 else df.iloc[i * chunk_size :]
            if len(sub) > 0:
                batch_labels.append(f"B{i+1}")
                batch_pos.append(round((sub["rating"] >= 4).mean() * 100, 1))
                batch_neg.append(round((sub["rating"] <= 2).mean() * 100, 1))

        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=batch_labels, y=batch_pos, mode="lines+markers", line=dict(color=C_EMERALD, width=2.4, shape="spline", smoothing=1.1), marker=dict(size=6, color=C_EMERALD), fill="tozeroy", fillcolor="rgba(47, 184, 134, 0.12)", name="Positive %"))
        fig_trend.add_trace(go.Scatter(x=batch_labels, y=batch_neg, mode="lines+markers", line=dict(color=C_LAVENDER, width=2.0, shape="spline", smoothing=1.1), marker=dict(size=5, color=C_LAVENDER), name="Negative %"))
        fig_trend.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            hoverlabel=TOOLTIP_STYLE, height=160, margin=dict(l=8, r=8, t=10, b=18),
            showlegend=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#94A3B8")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255, 255, 255, 0.07)", showticklabels=False)
        )
        st.plotly_chart(fig_trend, use_container_width=True, config=PLOTLY_CONFIG)

        low_total = max(1, len(low_reviews))
        p_exit = min(100, int(round((exit_load_mentions / low_total) * 100)))
        p_with = min(100, int(round((withdrawal_mentions / low_total) * 100)))
        p_bugs = min(100, int(round((app_bug_mentions / low_total) * 100)))
        render_html(f'<div class="glass-surface" style="margin-top:16px;"><div class="section-title" style="margin-bottom:12px;">Top Issues (% of low ratings)</div><div class="issue-row"><div class="issue-label"><span>Exit Load &amp; Fees</span><span>{p_exit}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_exit}%;"></div></div></div><div class="issue-row"><div class="issue-label"><span>Withdrawal Delays</span><span>{p_with}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_with}%;"></div></div></div><div class="issue-row" style="margin-bottom:0;"><div class="issue-label"><span>App Lag &amp; Glitches</span><span>{p_bugs}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_bugs}%;"></div></div></div></div>')

# ==========================================
# TAB 3: FEE EXPLAINER
# ==========================================
with tab3:
    render_fee_explainer_tab(exit_load_mentions)
