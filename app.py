import streamlit as st
import pandas as pd
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- GLASSMORPHISM & AMBIENT LIGHTING CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global App Background with Ambient Glow */
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(56, 189, 248, 0.14), transparent 35%),
                    radial-gradient(circle at 85% 20%, rgba(16, 185, 129, 0.12), transparent 35%),
                    linear-gradient(135deg, #0B1120 0%, #0F172A 45%, #061917 100%);
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Glassmorphic Hero Banner */
    .hero-header {
        background: rgba(30, 41, 59, 0.4);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 28px 32px;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35), 0 0 24px rgba(56, 189, 248, 0.08);
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0;
        letter-spacing: -0.02em;
    }

    /* Ambient Glow KPI Cards */
    .kpi-card {
        background: rgba(15, 23, 42, 0.45);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 16px;
        padding: 20px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25);
    }
    .kpi-card:hover {
        border-color: rgba(56, 189, 248, 0.55);
        box-shadow: 0 0 25px rgba(56, 189, 248, 0.2), 0 10px 30px rgba(0, 0, 0, 0.3);
        transform: translateY(-2px);
    }
    .kpi-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #94A3B8;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #F8FAFC;
    }

    /* Elevated Glass Section Card */
    .section-card {
        background: rgba(15, 23, 42, 0.38);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-top: 16px;
        margin-bottom: 24px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    }
    .section-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #38BDF8;
        margin-bottom: 6px;
    }
    .section-desc {
        font-size: 0.88rem;
        color: #94A3B8;
        margin-bottom: 12px;
    }

    /* Sleek Quote Card */
    .quote-card {
        background: rgba(30, 41, 59, 0.35);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-left: 3px solid #38BDF8;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 12px;
        font-size: 0.92rem;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(15, 23, 42, 0.5);
        backdrop-filter: blur(10px);
        padding: 6px;
        border-radius: 12px;
        gap: 8px;
        border: 1px solid rgba(255, 255, 255, 0.06);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #94A3B8;
    }
    .stTabs [aria-selected="true"] {
        background-color: #38BDF8 !important;
        color: #030712 !important;
        font-weight: 700;
    }

    /* Buttons */
    div.stButton > button {
        background: rgba(56, 189, 248, 0.15);
        color: #38BDF8;
        border: 1px solid rgba(56, 189, 248, 0.4);
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background: #38BDF8;
        color: #030712;
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.4);
    }
</style>
""", unsafe_allow_html=True)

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
            elif low in ["content", "review_text", "review"]:
                col_map[col] = "review_text"
            elif low in ["username", "user"]:
                col_map[col] = "user"
        df = df.rename(columns=col_map)
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(5).astype(int)
        df["review_text"] = df["review_text"].astype(str)
        if "user" not in df.columns:
            df["user"] = "Play Store User"
        return df, True
    else:
        sample_data = pd.DataFrame({
            "user": ["Aditya V.", "Priya S.", "Rohan M.", "Meera T."],
            "rating": [5, 4, 3, 2],
            "review_text": [
                "Cleanest UI for MF investments. Love the dark mode.",
                "Smooth SIP experience, instant redemption works well.",
                "Good app, but exit load calculations could be displayed upfront.",
                "Charged exit load unexpectedly. Transparency needs improvement."
            ]
        })
        return sample_data, False

df, file_found = load_reviews()

total_reviews = len(df)
avg_rating = df["rating"].mean()
pos_pct = (df["rating"] >= 4).mean() * 100
neg_pct = (df["rating"] <= 2).mean() * 100

# --- HERO ---
st.markdown(f"""
<div class="hero-header">
    <div style="font-size: 0.85rem; color: #38BDF8; font-weight: 600; letter-spacing: 0.08em; margin-bottom: 6px;">
        PRODUCT INTELLIGENCE PLATFORM
    </div>
    <div class="hero-title">Groww Review Pulse & Fee Inspector</div>
    <div style="color: #94A3B8; font-size: 0.95rem; margin-top: 6px;">
        Analyzing {total_reviews} Play Store Reviews • Goal: SBI Mutual Fund Continuity & Transparency
    </div>
</div>
""", unsafe_allow_html=True)

# --- KPI METRICS ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">TOTAL REVIEWS</div>
        <div class="kpi-value">{total_reviews}</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">AVG RATING</div>
        <div class="kpi-value">{avg_rating:.2f} ★</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">POSITIVE (4-5★)</div>
        <div class="kpi-value" style="color: #6EE7B7;">{pos_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">NEGATIVE (1-2★)</div>
        <div class="kpi-value" style="color: #F87171;">{neg_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- TABS ---
tab1, tab2, tab3 = st.tabs(["📊 Sentiment & Ratings", "💬 User Quotes", "🧮 Fee Simulator"])

with tab1:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">Rating Distribution</div>
        <div class="section-desc">Visual breakdown of user ratings across the dataset.</div>
    </div>
    """, unsafe_allow_html=True)
    rating_counts = df["rating"].value_counts().reindex([5, 4, 3, 2, 1], fill_value=0)
    st.bar_chart(rating_counts, color="#38BDF8")

with tab2:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">Verified User Feedback</div>
        <div class="section-desc">Direct snippets from the Play Store dataset.</div>
    </div>
    """, unsafe_allow_html=True)
    for _, row in df.head(10).iterrows():
        stars = "★" * int(row["rating"])
        st.markdown(f"""
        <div class="quote-card">
            <strong>{row['user']}</strong> • {stars} ({row['rating']})<br>
            <div style="margin-top: 4px; color: #E2E8F0;">"{row['review_text']}"</div>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">Exit Load Fee Simulator</div>
        <div class="section-desc">Estimating fees to improve transparency for investors.</div>
    </div>
    """, unsafe_allow_html=True)
    c_left, c_right = st.columns(2)
    with c_left:
        inv = st.number_input("Redemption Amount (₹)", value=50000, step=1000)
        days = st.slider("Holding Period (Days)", 1, 365, 90)
    with c_right:
        fee = (inv * 0.01) if days < 365 else 0
        st.metric("Estimated Exit Load", f"₹ {fee:,.2f}")
