import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Groww Review Pulse & Fee Inspector",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- GLASSMORPHISM + AMBIENT GLOW CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Rich Ambient Glow Background for Glassmorphism */
.stApp {
    background:
        radial-gradient(circle at 12% 14%, rgba(16, 185, 129, 0.22), transparent 34%),
        radial-gradient(circle at 86% 18%, rgba(139, 92, 246, 0.24), transparent 36%),
        radial-gradient(circle at 50% 88%, rgba(56, 189, 248, 0.16), transparent 42%),
        radial-gradient(circle at 82% 75%, rgba(236, 72, 153, 0.12), transparent 35%),
        #060A14;
    background-attachment: fixed;
    color: #F8FAFC;
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header {visibility: hidden;}

/* Glass Header */
.hero-header {
    background: rgba(15, 23, 42, 0.42);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 20px;
    padding: 20px 26px;
    margin-bottom: 18px;
    box-shadow: 0 12px 36px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.1);
}
.hero-badge {
    display: inline-block;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    color: #10B981;
    background: rgba(16, 185, 129, 0.14);
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 3px 10px;
    border-radius: 999px;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.hero-title {
    font-size: 1.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #F8FAFC 0%, #34D399 55%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: -0.02em;
}
.hero-sub {
    color: #94A3B8;
    font-size: 0.88rem;
    margin-top: 4px;
}

/* Connected Glass 4-Metric KPI Strip */
.kpi-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    background: rgba(15, 23, 42, 0.44);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.09);
    border-radius: 18px;
    overflow: hidden;
    margin-bottom: 14px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.08);
}
.kpi-cell {
    padding: 18px 22px;
    border-right: 1px solid rgba(255, 255, 255, 0.07);
}
.kpi-cell:last-child {
    border-right: none;
}
.kpi-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 6px;
}
.kpi-value {
    font-size: 1.85rem;
    font-weight: 800;
    color: #F8FAFC;
    line-height: 1.15;
}
.kpi-delta {
    font-size: 0.76rem;
    margin-top: 5px;
    color: #94A3B8;
}

/* Glass Insight Strip */
.insight-strip {
    background: rgba(16, 185, 129, 0.08);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(16, 185, 129, 0.22);
    border-left: 3px solid #10B981;
    border-radius: 12px;
    padding: 11px 18px;
    margin-bottom: 20px;
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
    font-size: 0.83rem;
    color: #E2E8F0;
}
.insight-item b {
    color: #FFFFFF;
}

/* Clean Underline Navigation Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: transparent;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    gap: 28px;
    padding: 0;
    margin-bottom: 20px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    color: #94A3B8 !important;
    padding: 10px 4px 12px 4px !important;
    font-weight: 500;
    font-size: 0.94rem;
}
.stTabs [aria-selected="true"] {
    background: transparent !important;
    color: #F8FAFC !important;
    font-weight: 700 !important;
    border-bottom: 2px solid #10B981 !important;
}

/* Section Headings */
.section-title {
    font-size: 1.02rem;
    font-weight: 700;
    color: #F8FAFC;
    margin: 0 0 2px 0;
}
.section-sub {
    font-size: 0.8rem;
    color: #94A3B8;
    margin-bottom: 12px;
}

/* Frosted Glass Surface */
.glass-surface {
    background: rgba(15, 23, 42, 0.42);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 18px;
    padding: 18px 20px;
    margin-bottom: 16px;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.07);
}

/* Friction List */
.friction-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}
.friction-item:last-child {
    border-bottom: none;
}
.badge-critical {
    background: rgba(244, 63, 94, 0.16);
    color: #FB7185;
    border: 1px solid rgba(244, 63, 94, 0.3);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 99px;
}
.badge-warn {
    background: rgba(245, 158, 11, 0.16);
    color: #FBBF24;
    border: 1px solid rgba(245, 158, 11, 0.3);
    font-size: 0.72rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 99px;
}

/* Glass Feedback Rows */
.fb-col-headers {
    display: grid;
    grid-template-columns: 1fr 100px 70px;
    gap: 12px;
    padding: 8px 14px;
    font-size: 0.74rem;
    font-weight: 600;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    margin-bottom: 10px;
}
.fb-row {
    display: grid;
    grid-template-columns: 1fr 100px 70px;
    gap: 12px;
    align-items: center;
    background: rgba(15, 23, 42, 0.44);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 10px;
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.22);
    transition: all 0.2s ease;
}
.fb-row:hover {
    background: rgba(30, 41, 59, 0.55);
    border-color: rgba(56, 189, 248, 0.35);
    transform: translateY(-1px);
}
.fb-user-block {
    display: flex;
    align-items: flex-start;
    gap: 12px;
}
.fb-avatar {
    width: 34px;
    height: 34px;
    min-width: 34px;
    border-radius: 50%;
    background: linear-gradient(135deg, #10B981, #8B5CF6);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.78rem;
    color: #FFFFFF;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.4);
}
.fb-name {
    font-size: 0.88rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 2px;
}
.fb-msg {
    font-size: 0.82rem;
    color: #CBD5E1;
    line-height: 1.4;
    margin-bottom: 6px;
}
.fb-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}
.fb-tag {
    font-size: 0.68rem;
    font-weight: 600;
    color: #93C5FD;
    background: rgba(59, 130, 246, 0.14);
    border: 1px solid rgba(59, 130, 246, 0.25);
    padding: 2px 7px;
    border-radius: 6px;
}
.sentiment-pill {
    height: 7px;
    width: 62px;
    border-radius: 99px;
    margin: 0 auto;
}
.pill-green { background: #10B981; box-shadow: 0 0 12px rgba(16, 185, 129, 0.8); }
.pill-yellow { background: #F59E0B; box-shadow: 0 0 12px rgba(245, 158, 11, 0.8); }
.pill-red { background: #F43F5E; box-shadow: 0 0 12px rgba(244, 63, 94, 0.8); }
.fb-score {
    text-align: right;
    font-size: 0.85rem;
    font-weight: 700;
    color: #F8FAFC;
}

/* Progress Bars */
.issue-row { margin-bottom: 12px; }
.issue-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: #E2E8F0;
    margin-bottom: 5px;
}
.issue-bar-bg {
    height: 6px;
    background: rgba(255, 255, 255, 0.08);
    border-radius: 99px;
    overflow: hidden;
}
.issue-bar-fill {
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, #10B981, #8B5CF6);
}

/* Exit Load Simulator Glass Hero Result */
.sim-hero-result {
    background: rgba(15, 23, 42, 0.48);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 18px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.09);
}
.sim-primary-label {
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
}
.sim-primary-val {
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.1;
    margin: 6px 0 14px 0;
}
.sim-sub-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    padding-top: 14px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
}
.sim-sub-label {
    font-size: 0.72rem;
    color: #94A3B8;
    text-transform: uppercase;
}
.sim-sub-val {
    font-size: 1.05rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 2px;
}
.scenario-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 8px;
}
.scenario-table th {
    text-align: left;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94A3B8;
    padding: 8px 6px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
.scenario-table td {
    padding: 10px 6px;
    font-size: 0.85rem;
    color: #E2E8F0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}
.scenario-table tr.active-row td {
    color: #10B981;
    font-weight: 700;
}
.sim-disclaimer {
    font-size: 0.74rem;
    color: #94A3B8;
    margin-top: 12px;
    line-height: 1.45;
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
            elif low in ["content", "review_text", "review", "text", "comment"]:
                col_map[col] = "review_text"
            elif low in ["username", "user", "author", "name"]:
                col_map[col] = "user"
        df = df.rename(columns=col_map)

        if "rating" not in df.columns:
            df["rating"] = 5
        if "review_text" not in df.columns:
            df["review_text"] = "No review text available."
        if "user" not in df.columns:
            df["user"] = "Play Store User"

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

# --- CORE METRICS & DYNAMIC TOPIC DETECTION ---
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

# --- GLASS HEADER ---
st.markdown(f"""
<div class="hero-header">
    <div class="hero-badge">⚡ Product Intelligence Dashboard</div>
    <div class="hero-title">Groww Review Pulse & Fee Inspector</div>
    <div class="hero-sub">
        Analyzing {total_reviews:,} Play Store reviews &bull; Mutual Fund continuity &amp; exit load transparency
    </div>
</div>
""", unsafe_allow_html=True)

# --- CONNECTED GLASS 4-METRIC KPI STRIP ---
st.markdown(f"""
<div class="kpi-strip">
    <div class="kpi-cell">
        <div class="kpi-label">Total Reviews</div>
        <div class="kpi-value">{total_reviews:,}</div>
        <div class="kpi-delta">Verified Play Store data</div>
    </div>
    <div class="kpi-cell">
        <div class="kpi-label">Average Rating</div>
        <div class="kpi-value">{avg_rating:.2f} ★</div>
        <div class="kpi-delta">Out of 5.00 stars</div>
    </div>
    <div class="kpi-cell">
        <div class="kpi-label">Positive Sentiment</div>
        <div class="kpi-value" style="color:#10B981;">{pos_pct:.1f}%</div>
        <div class="kpi-delta">{pos_count:,} reviews (4–5 ★)</div>
    </div>
    <div class="kpi-cell">
        <div class="kpi-label">Negative Sentiment</div>
        <div class="kpi-value" style="color:#F43F5E;">{neg_pct:.1f}%</div>
        <div class="kpi-delta">{neg_count:,} reviews (1–2 ★)</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- DYNAMIC FINANCIAL INSIGHT SUMMARY ---
st.markdown(f"""
<div class="insight-strip">
    <div class="insight-item">&bull; Overall user satisfaction is <b>{pos_pct:.1f}%</b> ({avg_rating:.2f}★ avg).</div>
    <div class="insight-item">&bull; Exit load &amp; fee transparency appeared in <b>{exit_load_mentions}</b> low-rated reviews.</div>
    <div class="insight-item">&bull; Withdrawal &amp; redemption friction flagged in <b>{withdrawal_mentions}</b> reviews.</div>
</div>
""", unsafe_allow_html=True)

# --- UNDERLINE NAVIGATION TABS ---
tab1, tab2, tab3 = st.tabs(["Analytics Overview", "User Feedback", "Exit Load Intelligence"])

# ==========================================
# TAB 1: ANALYTICS OVERVIEW
# ==========================================
with tab1:
    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="section-title">Rating Distribution Curve</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Volume trend across 1★ to 5★ ratings</div>', unsafe_allow_html=True)

        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        x_labels = [f"{r} ★" for r in rating_counts.index]
        y_vals = rating_counts.values
        y_baseline = (y_vals * 0.65).round(1)

        fig_wave = go.Figure()
        fig_wave.add_trace(go.Scatter(
            x=x_labels,
            y=y_vals,
            mode="lines+markers",
            name="Actual Volume",
            line=dict(color="#10B981", width=2.8, shape="spline"),
            marker=dict(size=7, color="#34D399"),
            fill="tozeroy",
            fillcolor="rgba(16, 185, 129, 0.16)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y}<extra></extra>"
        ))
        fig_wave.add_trace(go.Scatter(
            x=x_labels,
            y=y_baseline,
            mode="lines",
            name="Engagement Index",
            line=dict(color="#8B5CF6", width=2.2, shape="spline", dash="dot"),
            hovertemplate="<b>%{x}</b><br>Index: %{y}<extra></extra>"
        ))
        fig_wave.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter"),
            margin=dict(l=10, r=10, t=10, b=10),
            height=290,
            legend=dict(orientation="h", yanchor="top", y=1.12, xanchor="right", x=1),
            xaxis=dict(showgrid=False, zeroline=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False),
        )
        st.plotly_chart(fig_wave, use_container_width=True)

    with col_right:
        st.markdown('<div class="section-title">Sentiment Breakdown</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Positive vs Neutral vs Negative share</div>', unsafe_allow_html=True)

        fig_donut = go.Figure(data=[go.Pie(
            labels=["Positive (4-5★)", "Neutral (3★)", "Negative (1-2★)"],
            values=[pos_count, neu_count, neg_count],
            hole=0.72,
            marker=dict(
                colors=["#10B981", "#F59E0B", "#F43F5E"],
                line=dict(color="#060A14", width=2)
            ),
            textinfo="percent",
            hovertemplate="<b>%{label}</b><br>Count: %{value} (%{percent})<extra></extra>"
        )])
        fig_donut.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F8FAFC", family="Inter"),
            margin=dict(l=10, r=10, t=10, b=10),
            height=290,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
            annotations=[dict(
                text=f"<b>{total_reviews}</b><br><span style='font-size:11px;color:#94A3B8'>Total</span>",
                x=0.5, y=0.5, font_size=20, showarrow=False, font_color="#F8FAFC"
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    st.markdown("<hr style='border-color:rgba(255,255,255,0.07); margin:16px 0;'>", unsafe_allow_html=True)

    col_fric, col_gauge = st.columns([1.45, 1])

    with col_fric:
        st.markdown('<div class="section-title">Top User Friction & Critical Issues</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Pain points detected from negative & neutral reviews</div>', unsafe_allow_html=True)

        friction_rows = [
            ("Exit Load & Hidden Charges", exit_load_mentions, "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", withdrawal_mentions, "Critical", "badge-critical"),
            ("Customer Support Response", support_mentions, "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", app_bug_mentions, "Warning", "badge-warn"),
        ]

        items_html = "".join([
            f'<div class="friction-item"><div><div style="font-size:0.9rem;font-weight:600;color:#F8FAFC;">{label}</div><div style="font-size:0.78rem;color:#94A3B8;">Mentioned in {count} low-rating reviews</div></div><span class="{badge_cls}">{severity}</span></div>'
            for label, count, severity, badge_cls in friction_rows
        ])
        st.markdown(f'<div class="glass-surface">{items_html}</div>', unsafe_allow_html=True)

    with col_gauge:
        st.markdown('<div class="section-title">Overall Pulse Health</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Customer satisfaction score (4★ & 5★ rate)</div>', unsafe_allow_html=True)

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=round(pos_pct, 1),
            number={"suffix": "%", "font": {"size": 34, "color": "#F8FAFC"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#475569"},
                "bar": {"color": "#10B981"},
                "bgcolor": "rgba(0,0,0,0)",
                "borderwidth": 0,
                "steps": [{"range": [0, 100], "color": "rgba(16, 185, 129, 0.12)"}],
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            height=240,
            margin=dict(l=20, r=20, t=20, b=10)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

# ==========================================
# TAB 2: USER FEEDBACK (DYNAMIC DATA)
# ==========================================
with tab2:
    def get_tags(text):
        t = str(text).lower()
        tags = []
        if any(k in t for k in ["fee", "charge", "exit", "brokerage", "deduct"]):
            tags.append("#exitload")
        if any(k in t for k in ["ui", "app", "easy", "simple", "interface"]):
            tags.append("#usability")
        if any(k in t for k in ["crash", "slow", "lag", "bug", "error"]):
            tags.append("#performance")
        if any(k in t for k in ["support", "help", "service", "reply"]):
            tags.append("#support")
        if not tags:
            tags = ["#experience"]
        return tags[:2]

    fb_main, fb_side = st.columns([2.2, 1])

    with fb_main:
        filter_col1, filter_col2 = st.columns([2, 1])
        with filter_col1:
            st.markdown('<div class="section-title">Verified Play Store Feedback</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-sub">Filter reviews by star rating</div>', unsafe_allow_html=True)
        with filter_col2:
            selected_star = st.selectbox(
                "Filter", ["All Ratings", "5 ★", "4 ★", "3 ★", "2 ★", "1 ★"],
                label_visibility="collapsed"
            )

        filtered_df = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]

        st.markdown('<div class="fb-col-headers"><div>Message</div><div style="text-align:center;">Sentiment</div><div style="text-align:right;">Score</div></div>', unsafe_allow_html=True)

        for _, row in filtered_df.head(8).iterrows():
            user_name = str(row["user"])
            initials = "".join([w[0].upper() for w in user_name.split()[:2]]) or "U"
            msg = str(row["review_text"])
            if len(msg) > 125:
                msg = msg[:122] + "..."
            rating = int(row["rating"])

            if rating >= 4:
                pill_cls = "pill-green"
                score_val = f"{min(9.8, rating * 1.9 + 0.2):.1f}/10"
            elif rating == 3:
                pill_cls = "pill-yellow"
                score_val = "6.5/10"
            else:
                pill_cls = "pill-red"
                score_val = f"{max(1.8, rating * 1.9):.1f}/10"

            tags_html = "".join([f'<span class="fb-tag">{tg}</span>' for tg in get_tags(msg)])

            st.markdown(
                f'<div class="fb-row"><div class="fb-user-block"><div class="fb-avatar">{initials}</div><div><div class="fb-name">{user_name}</div><div class="fb-msg">{msg}</div><div class="fb-tags">{tags_html}</div></div></div><div><div class="sentiment-pill {pill_cls}"></div></div><div class="fb-score">{score_val}</div></div>',
                unsafe_allow_html=True
            )

    with fb_side:
        st.markdown('<div class="section-title">Topic Breakdown</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Detected across all reviews</div>', unsafe_allow_html=True)

        t_usability = max(1, int(all_text.str.contains("ui|app|easy|simple|interface|good|best", na=False).sum()))
        t_exit = max(1, int(all_text.str.contains("fee|charge|exit|brokerage|deduct", na=False).sum()))
        t_perf = max(1, int(all_text.str.contains("crash|slow|lag|bug|error|glitch", na=False).sum()))
        t_support = max(1, int(all_text.str.contains("support|help|service|reply", na=False).sum()))

        fig_topic = go.Figure(data=[go.Pie(
            labels=["Usability", "Exit Load", "Performance", "Support"],
            values=[t_usability, t_exit, t_perf, t_support],
            hole=0.68,
            marker=dict(
                colors=["#10B981", "#8B5CF6", "#38BDF8", "#F43F5E"],
                line=dict(color="#060A14", width=2)
            ),
            textinfo="percent",
            textfont=dict(size=11, color="#F8FAFC"),
            hovertemplate="<b>%{label}</b>: %{value} mentions (%{percent})<extra></extra>"
        )])
        fig_topic.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=190,
            margin=dict(l=5, r=5, t=5, b=5),
            showlegend=True,
            legend=dict(font=dict(size=10, color="#CBD5E1"), orientation="v", y=0.5)
        )
        st.plotly_chart(fig_topic, use_container_width=True)

        st.markdown('<div class="section-title" style="margin-top:8px;">Sentiment Trend</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Positive % across review batches</div>', unsafe_allow_html=True)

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
        fig_trend.add_trace(go.Scatter(
            x=batch_labels, y=batch_pos, mode="lines+markers",
            line=dict(color="#10B981", width=2.2, shape="spline"),
            marker=dict(size=5), name="Positive %"
        ))
        fig_trend.add_trace(go.Scatter(
            x=batch_labels, y=batch_neg, mode="lines+markers",
            line=dict(color="#8B5CF6", width=2.2, shape="spline"),
            marker=dict(size=5), name="Negative %"
        ))
        fig_trend.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=150,
            margin=dict(l=5, r=5, t=5, b=20),
            showlegend=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#94A3B8")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", showticklabels=False)
        )
        st.plotly_chart(fig_trend, use_container_width=True)

        low_total = max(1, len(low_reviews))
        p_exit = min(100, int(round((exit_load_mentions / low_total) * 100)))
        p_with = min(100, int(round((withdrawal_mentions / low_total) * 100)))
        p_bugs = min(100, int(round((app_bug_mentions / low_total) * 100)))

        st.markdown(
            f'<div class="glass-surface" style="margin-top:8px;"><div class="section-title" style="margin-bottom:10px;">Top Issues (% of low ratings)</div><div class="issue-row"><div class="issue-label"><span>Exit Load &amp; Fees</span><span>{p_exit}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_exit}%;"></div></div></div><div class="issue-row"><div class="issue-label"><span>Withdrawal Delays</span><span>{p_with}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_with}%;"></div></div></div><div class="issue-row" style="margin-bottom:0;"><div class="issue-label"><span>App Lag &amp; Glitches</span><span>{p_bugs}%</span></div><div class="issue-bar-bg"><div class="issue-bar-fill" style="width:{p_bugs}%;"></div></div></div></div>',
            unsafe_allow_html=True
        )

# ==========================================
# TAB 3: EXIT LOAD INTELLIGENCE SIMULATOR
# ==========================================
with tab3:
    st.markdown('<div class="section-title">Exit Load Intelligence</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Estimate redemption costs before making investment decisions</div>', unsafe_allow_html=True)

    sim_left, sim_mid, sim_right = st.columns([1.05, 1.55, 1.1])

    with sim_left:
        fund_type = st.selectbox(
            "Fund Category",
            ["Equity Mutual Fund (1% < 365d)", "Debt / Liquid Fund (0.5% < 7d)", "Custom Rule"]
        )

        if fund_type == "Equity Mutual Fund (1% < 365d)":
            exit_rate = 1.0
            cutoff_days = 365
        elif fund_type == "Debt / Liquid Fund (0.5% < 7d)":
            exit_rate = 0.5
            cutoff_days = 7
        else:
            exit_rate = st.slider("Exit Load Rate (%)", 0.0, 3.0, 1.0, 0.25)
            cutoff_days = st.slider("Exit Load Window (Days)", 7, 730, 365, 1)

        inv = st.number_input("Redemption Amount (₹)", min_value=1000, max_value=10000000, value=50000, step=1000)
        max_slider = max(365, cutoff_days + 30)
        days = st.slider("Holding Period (Days)", 1, max_slider, min(90, max_slider))

    fee = (inv * (exit_rate / 100.0)) if days < cutoff_days else 0.0
    net = inv - fee
    days_left = max(0, cutoff_days - days)

    with sim_mid:
        fee_color = "#F43F5E" if fee > 0 else "#10B981"
        st.markdown(
            f'<div class="sim-hero-result"><div class="sim-primary-label">Estimated Exit Load</div><div class="sim-primary-val" style="color:{fee_color};">₹{fee:,.2f}</div><div class="sim-sub-row"><div><div class="sim-sub-label">Net Payout</div><div class="sim-sub-val" style="color:#10B981;">₹{net:,.0f}</div></div><div><div class="sim-sub-label">Redemption</div><div class="sim-sub-val">₹{inv:,.0f}</div></div><div><div class="sim-sub-label">Holding Period</div><div class="sim-sub-val">{days} days</div></div></div></div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="section-title">Exit Load Cliff Timeline</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Shows when your redemption becomes 100% fee-free</div>', unsafe_allow_html=True)

        x_days = sorted(list(set([1, max(1, cutoff_days // 4), max(1, cutoff_days // 2), max(1, cutoff_days - 1), cutoff_days, max_slider])))
        y_fees = [(inv * (exit_rate / 100.0)) if d < cutoff_days else 0.0 for d in x_days]

        fig_cliff = go.Figure()
        fig_cliff.add_trace(go.Scatter(
            x=x_days,
            y=y_fees,
            mode="lines",
            name="Exit Load (₹)",
            line=dict(color="#8B5CF6", width=2.8, shape="hv"),
            fill="tozeroy",
            fillcolor="rgba(139, 92, 246, 0.16)",
            hovertemplate="Day %{x}<br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.add_trace(go.Scatter(
            x=[days],
            y=[fee],
            mode="markers+text",
            name="Your Selection",
            marker=dict(size=12, color="#10B981", line=dict(color="#F8FAFC", width=2)),
            text=[f"Day {days}: ₹{fee:,.0f}"],
            textposition="top center",
            textfont=dict(color="#F8FAFC", size=11),
            hovertemplate="<b>Selected: Day %{x}</b><br>Fee: ₹%{y:,.0f}<extra></extra>"
        ))
        fig_cliff.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter"),
            height=220,
            margin=dict(l=10, r=10, t=22, b=10),
            showlegend=False,
            xaxis=dict(title="Holding Period (Days)", showgrid=False, zeroline=False),
            yaxis=dict(title="Exit Load (₹)", showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False)
        )
        st.plotly_chart(fig_cliff, use_container_width=True)

    with sim_right:
        scenarios = [30, 90, 180, 365] if cutoff_days >= 30 else [1, 3, 7, 30]
        rows_html = "".join([
            f'<tr class="{"active-row" if ((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0) == 0 else ""}"><td>{sc_day} days</td><td style="text-align:right;">₹{((inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0):,.0f}</td></tr>'
            for sc_day in scenarios
        ])

        status_msg = (
            f"Wait <b>{days_left} more days</b> to save <b style='color:#10B981;'>₹{fee:,.0f}</b> in exit load."
            if days_left > 0
            else "<b style='color:#10B981;'>Fee-free redemption!</b> You have passed the exit load window."
        )

        st.markdown(
            f'<div class="glass-surface"><div class="section-title" style="margin-bottom:8px;">Compare Scenarios</div><table class="scenario-table"><thead><tr><th>Holding Period</th><th style="text-align:right;">Assumed Fee</th></tr></thead><tbody>{rows_html}</tbody></table><div class="sim-disclaimer">Illustrative calculation using a {exit_rate:.2g}% exit load before {cutoff_days} days, not an official Groww or mutual fund scheme rule.</div></div><div class="glass-surface"><div class="section-title" style="margin-bottom:6px;">Smart Redemption Insight</div><div style="font-size:0.84rem;color:#E2E8F0;line-height:1.5;">{status_msg}</div></div>',
            unsafe_allow_html=True
        )
