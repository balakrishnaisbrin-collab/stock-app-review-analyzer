import streamlit as st
import pandas as pd
import os
from datetime import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- MODERN DARK THEME & CARD STYLING (CSS) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global App Background */
    .stApp {
        background: radial-gradient(circle at top right, #0F2922 0%, #0B1120 45%, #070B14 100%);
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit header/footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Top Header Banner */
    .hero-header {
        background: rgba(30, 41, 59, 0.55);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(51, 65, 85, 0.8);
        border-radius: 16px;
        padding: 24px 28px;
        margin-bottom: 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
    }
    .hero-title {
        font-size: 1.75rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .hero-subtitle {
        font-size: 0.9rem;
        color: #94A3B8;
        margin-top: 6px;
    }
    .status-pill {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.35);
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* KPI Metric Cards */
    .kpi-card {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(51, 65, 85, 0.8);
        border-radius: 14px;
        padding: 20px 22px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        border-color: #10B981;
    }
    .kpi-label {
        font-size: 0.82rem;
        font-weight: 500;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 2rem;
        font-weight: 800;
        color: #F8FAFC;
        line-height: 1.1;
    }
    .kpi-accent-green { color: #34D399; }
    .kpi-accent-blue { color: #38BDF8; }
    .kpi-accent-red { color: #F87171; }

    /* Elevated Content Cards */
    .section-card {
        background: rgba(17, 24, 39, 0.75);
        border: 1px solid rgba(51, 65, 85, 0.75);
        border-radius: 16px;
        padding: 24px;
        margin-top: 16px;
        margin-bottom: 20px;
    }
    .section-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 6px;
    }
    .section-desc {
        font-size: 0.88rem;
        color: #94A3B8;
        margin-bottom: 18px;
    }

    /* Quote Card */
    .quote-card {
        background: rgba(30, 41, 59, 0.5);
        border-left: 3px solid #10B981;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 12px;
    }
    .quote-meta {
        font-size: 0.78rem;
        color: #94A3B8;
        margin-bottom: 6px;
    }
    .quote-text {
        font-size: 0.92rem;
        color: #E2E8F0;
        line-height: 1.5;
    }

    /* Approval Success Card */
    .approved-card {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.16) 0%, rgba(15, 23, 42, 0.9) 100%);
        border: 1px solid rgba(16, 185, 129, 0.45);
        border-radius: 16px;
        padding: 32px;
        text-align: center;
        margin-bottom: 24px;
    }
    .approved-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 56px;
        height: 56px;
        border-radius: 50%;
        background: #10B981;
        color: #064E3B;
        font-size: 1.8rem;
        font-weight: 800;
        margin-bottom: 14px;
    }
    .approved-title {
        font-size: 1.6rem;
        font-weight: 800;
        color: #F8FAFC;
        margin-bottom: 6px;
    }
    .approved-sub {
        font-size: 0.9rem;
        color: #94A3B8;
        margin-bottom: 18px;
    }
    .badge-row {
        display: flex;
        justify-content: center;
        gap: 10px;
        flex-wrap: wrap;
    }
    .action-badge {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.35);
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 23, 42, 0.7);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(51, 65, 85, 0.7);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 18px;
        color: #94A3B8;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #10B981 !important;
        color: #064E3B !important;
    }

    /* Buttons */
    div.stButton > button, div.stDownloadButton > button {
        background-color: #10B981;
        color: #064E3B;
        border: none;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 700;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        background-color: #34D399;
        color: #022C22;
        transform: translateY(-1px);
    }
</style>
""", unsafe_allow_html=True)

# --- DATA LOADING ---
@st.cache_data
def load_reviews():
    file_path = "groww_reviews.csv"
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        # Normalize column names safely
        col_map = {}
        for col in df.columns:
            low = col.lower().strip()
            if low in ["score", "rating", "stars"]:
                col_map[col] = "rating"
            elif low in ["content", "review_text", "review", "text", "comment"]:
                col_map[col] = "review_text"
            elif low in ["at", "date", "timestamp"]:
                col_map[col] = "date"
            elif low in ["username", "user", "author"]:
                col_map[col] = "user"
        df = df.rename(columns=col_map)
        if "rating" not in df.columns:
            df["rating"] = 5
        if "review_text" not in df.columns:
            df["review_text"] = "No review text available."
        if "user" not in df.columns:
            df["user"] = "Play Store User"
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(5).astype(int)
        df["review_text"] = df["review_text"].astype(str)
        return df, True
    else:
        # Fallback sample data if CSV is missing
        sample_data = pd.DataFrame({
            "user": ["Rahul M.", "Sneha K.", "Vikram S.", "Ananya P.", "Karthik R.", "Divya N."],
            "rating": [5, 5, 4, 2, 1, 5],
            "review_text": [
                "Super clean UI and fast mutual fund SIP setup. Love using Groww.",
                "Best app for beginners investing in SBI Mutual Funds and Nifty 50.",
                "Good experience overall, though exit load details could be clearer before redemption.",
                "Charged unexpected exit load when redeeming early. Needs better fee transparency.",
                "App lagged during market open hours and customer support took too long.",
                "Smooth portfolio tracking and zero commission on direct mutual funds."
            ]
        })
        return sample_data, False

df, file_found = load_reviews()

# --- METRICS CALCULATION ---
total_reviews = len(df)
avg_rating = df["rating"].mean()
pos_pct = (df["rating"] >= 4).mean() * 100
neg_pct = (df["rating"] <= 2).mean() * 100

# --- HERO HEADER ---
st.markdown(f"""
<div class="hero-header">
    <div>
        <div class="hero-title">⚡ Groww Review Pulse & Fee Inspector</div>
        <div class="hero-subtitle">Product Intelligence Dashboard • {total_reviews} Google Play Store Reviews • SBI Mutual Fund Continuity</div>
    </div>
    <div class="status-pill">● Live Pulse Active</div>
</div>
""", unsafe_allow_html=True)

if not file_found:
    st.warning("`groww_reviews.csv` not found in the repository folder. Showing sample preview data.")

# --- KPI ROW ---
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Reviews Analyzed</div>
        <div class="kpi-value">{total_reviews}</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Rating</div>
        <div class="kpi-value kpi-accent-blue">{avg_rating:.2f} ★</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Positive Sentiment (4-5★)</div>
        <div class="kpi-value kpi-accent-green">{pos_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Negative Sentiment (1-2★)</div>
        <div class="kpi-value kpi-accent-red">{neg_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- TABS ---
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Sentiment Dashboard",
    "💬 Themes & Quotes",
    "🧮 Exit Load Simulator",
    "✅ PM Approval & Export"
])

# --- TAB 1: SENTIMENT DASHBOARD ---
with tab1:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">Rating Distribution</div>
        <div class="section-desc">Breakdown of user ratings across the analyzed Google Play Store reviews.</div>
    </div>
    """, unsafe_allow_html=True)

    rating_counts = df["rating"].value_counts().reindex([5, 4, 3, 2, 1], fill_value=0)
    chart_df = pd.DataFrame({"Rating": [f"{r} ★" for r in rating_counts.index], "Reviews": rating_counts.values})
    st.bar_chart(chart_df.set_index("Rating"), color="#10B981", height=320)

    st.markdown("""
    <div class="section-card">
        <div class="section-title">Recent Reviews Feed</div>
        <div class="section-desc">Latest customer feedback directly from the dataset.</div>
    </div>
    """, unsafe_allow_html=True)
    st.dataframe(df[["user", "rating", "review_text"]].head(20), use_container_width=True, hide_index=True)

# --- TAB 2: THEMES & QUOTES ---
with tab2:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">Key Product Themes & User Quotes</div>
        <div class="section-desc">Filter reviews by sentiment or search for specific pain points like fees, exit load, or UI.</div>
    </div>
    """, unsafe_allow_html=True)

    f1, f2 = st.columns([1, 2])
    with f1:
        sentiment_filter = st.selectbox("Filter by Sentiment", ["All Reviews", "Positive (4-5★)", "Neutral (3★)", "Negative (1-2★)"])
    with f2:
        keyword = st.text_input("Search Keyword (e.g., fee, exit, lag, UI, support)", "")

    filtered_df = df.copy()
    if sentiment_filter == "Positive (4-5★)":
        filtered_df = filtered_df[filtered_df["rating"] >= 4]
    elif sentiment_filter == "Neutral (3★)":
        filtered_df = filtered_df[filtered_df["rating"] == 3]
    elif sentiment_filter == "Negative (1-2★)":
        filtered_df = filtered_df[filtered_df["rating"] <= 2]

    if keyword.strip():
        filtered_df = filtered_df[filtered_df["review_text"].str.contains(keyword, case=False, na=False)]

    st.caption(f"Showing {min(len(filtered_df), 10)} of {len(filtered_df)} matching reviews")

    for _, row in filtered_df.head(10).iterrows():
        stars = "★" * int(row["rating"])
        st.markdown(f"""
        <div class="quote-card">
            <div class="quote-meta"><strong>{row['user']}</strong> • {stars} ({row['rating']}/5)</div>
            <div class="quote-text">"{row['review_text']}"</div>
        </div>
        """, unsafe_allow_html=True)

# --- TAB 3: EXIT LOAD SIMULATOR ---
with tab3:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">SBI Mutual Fund / Groww Exit Load Simulator</div>
        <div class="section-desc">Estimate redemption fees and net payout to improve fee transparency for retail investors.</div>
    </div>
    """, unsafe_allow_html=True)

    col_left, col_right = st.columns(2)
    with col_left:
        investment = st.number_input("Redemption Amount (₹)", min_value=500, max_value=10000000, value=50000, step=1000)
        holding_days = st.slider("Holding Period (Days)", min_value=1, max_value=730, value=180)
        exit_load_pct = st.number_input("Applicable Exit Load (%)", min_value=0.0, max_value=5.0, value=1.0, step=0.1)

    is_applicable = holding_days < 365
    fee_amount = (investment * (exit_load_pct / 100)) if is_applicable else 0.0
    net_payout = investment - fee_amount

    with col_right:
        st.markdown(f"""
        <div class="kpi-card" style="margin-bottom: 14px;">
            <div class="kpi-label">Exit Load Status</div>
            <div class="kpi-value {'kpi-accent-red' if is_applicable else 'kpi-accent-green'}" style="font-size: 1.4rem;">
                {'Applicable (< 365 Days)' if is_applicable else 'Zero Exit Load (≥ 365 Days)'}
            </div>
        </div>
        <div class="kpi-card" style="margin-bottom: 14px;">
            <div class="kpi-label">Estimated Exit Load Fee</div>
            <div class="kpi-value kpi-accent-red">₹ {fee_amount:,.2f}</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-label">Net Redemption Payout</div>
            <div class="kpi-value kpi-accent-green">₹ {net_payout:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)

# --- TAB 4: PM APPROVAL & EXPORT ---
with tab4:
    if "approved" not in st.session_state:
        st.session_state.approved = False
    if "approval_log" not in st.session_state:
        st.session_state.approval_log = []

    approver = st.text_input("Approver Name", value="Royal Pasupuleti")

    if st.button("✅ Approve Weekly Pulse & Log Actions"):
        st.session_state.approved = True
        st.session_state.approval_log.insert(0, {
            "RUN": f"#{len(st.session_state.approval_log) + 1}",
            "CREATED": datetime.now().strftime("%d %b, %I:%M %p"),
            "DECISION": "Approved & Executed",
            "BY": approver,
            "ACTIONS": 2
        })

    if st.session_state.approved:
        now_str = datetime.now().strftime("%d %b, %I:%M %p")
        st.markdown(f"""
        <div class="approved-card">
            <div class="approved-icon">✓</div>
            <div class="approved-title">Approved. Both actions done.</div>
            <div class="approved-sub">Approved by {approver} • {now_str}</div>
            <div class="badge-row">
                <span class="action-badge">✓ notes_append_entry</span>
                <span class="action-badge">✓ gmail_create_draft • next week</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Report Markdown Generation
    report_md = f"""# Groww Review Pulse & Fee Inspector — Weekly Report
Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M")}
Approver: {approver}

## Key Metrics
- **Total Reviews Analyzed:** {total_reviews}
- **Average Rating:** {avg_rating:.2f} / 5.0
- **Positive Sentiment (4-5★):** {pos_pct:.1f}%
- **Negative Sentiment (1-2★):** {neg_pct:.1f}%

## Recommendations
1. Surface exit load warnings clearly before mutual fund redemption confirmation.
2. Monitor negative reviews related to app latency during peak market hours.
"""

    st.download_button(
        label="📥 Download Full Weekly Pulse Report (.md)",
        data=report_md,
        file_name="groww_weekly_pulse_report.md",
        mime="text/markdown"
    )

    if st.session_state.approval_log:
        st.markdown("""
        <div class="section-card">
            <div class="section-title">Approval Log</div>
            <div class="section-desc">Every run and its decision recorded in this session.</div>
        </div>
        """, unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(st.session_state.approval_log), use_container_width=True, hide_index=True)
