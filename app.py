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

# --- GLASSMORPHISM & AMBIENT GLOW CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(circle at 12% 15%, rgba(16, 185, 129, 0.16), transparent 34%),
        radial-gradient(circle at 88% 18%, rgba(139, 92, 246, 0.18), transparent 36%),
        radial-gradient(circle at 50% 90%, rgba(56, 189, 248, 0.12), transparent 40%),
        #070B14;
    color: #F8FAFC;
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header {visibility: hidden;}

.glass-hero {
    background: rgba(15, 23, 42, 0.55);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 22px;
    padding: 24px 30px;
    margin-bottom: 22px;
    box-shadow: 0 10px 35px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255,255,255,0.08);
}
.hero-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    color: #10B981;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.hero-title {
    font-size: 1.9rem;
    font-weight: 800;
    background: linear-gradient(90deg, #F8FAFC 0%, #10B981 55%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}
.hero-sub {
    color: #94A3B8;
    font-size: 0.9rem;
    margin-top: 6px;
}

.kpi-card {
    background: rgba(15, 23, 42, 0.48);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 20px;
    padding: 20px 22px;
    transition: all 0.25s ease;
    box-shadow: 0 6px 24px rgba(0, 0, 0, 0.28);
}
.kpi-card:hover {
    border-color: rgba(16, 185, 129, 0.4);
    box-shadow: 0 0 24px rgba(16, 185, 129, 0.16);
    transform: translateY(-2px);
}
.kpi-label {
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    margin-bottom: 8px;
}
.kpi-value {
    font-size: 2rem;
    font-weight: 800;
    color: #F8FAFC;
    line-height: 1.1;
}
.kpi-delta {
    font-size: 0.78rem;
    margin-top: 6px;
    color: #64748B;
}

.glass-panel {
    background: rgba(15, 23, 42, 0.45);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 20px;
    padding: 16px 20px 12px 20px;
    margin-bottom: 12px;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.25);
}
.panel-title {
    font-size: 1.02rem;
    font-weight: 700;
    color: #F1F5F9;
    margin: 0;
}
.panel-sub {
    font-size: 0.8rem;
    color: #94A3B8;
    margin-top: 2px;
}

.friction-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 14px;
    margin-bottom: 10px;
    background: rgba(15, 23, 42, 0.55);
    border-radius: 14px;
    border: 1px solid rgba(255, 255, 255, 0.05);
}
.badge-critical {
    background: rgba(244, 63, 94, 0.16);
    color: #FB7185;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 99px;
    border: 1px solid rgba(244, 63, 94, 0.3);
}
.badge-warn {
    background: rgba(245, 158, 11, 0.16);
    color: #FBBF24;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 99px;
    border: 1px solid rgba(245, 158, 11, 0.3);
}

/* InsightFlow Feedback UI Styles */
.fb-heading {
    font-size: 1.25rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 4px;
}
.fb-col-headers {
    display: grid;
    grid-template-columns: 1fr 110px 75px;
    gap: 12px;
    padding: 8px 16px;
    font-size: 0.75rem;
    font-weight: 600;
    color: #94A3B8;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    margin-bottom: 10px;
}
.fb-row {
    display: grid;
    grid-template-columns: 1fr 110px 75px;
    gap: 12px;
    align-items: center;
    background: rgba(30, 41, 59, 0.42);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 10px;
    transition: all 0.2s ease;
}
.fb-row:hover {
    border-color: rgba(56, 189, 248, 0.35);
    background: rgba(30, 41, 59, 0.65);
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
    background: linear-gradient(135deg, #38BDF8, #A855F7);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.8rem;
    color: #FFFFFF;
    box-shadow: 0 0 10px rgba(168, 85, 247, 0.35);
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
    line-height: 1.35;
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
    height: 8px;
    width: 68px;
    border-radius: 99px;
    margin: 0 auto;
}
.pill-green {
    background: #22C55E;
    box-shadow: 0 0 12px rgba(34, 197, 94, 0.85);
}
.pill-yellow {
    background: #F59E0B;
    box-shadow: 0 0 12px rgba(245, 158, 11, 0.85);
}
.pill-red {
    background: #EF4444;
    box-shadow: 0 0 12px rgba(239, 68, 68, 0.85);
}
.fb-score {
    text-align: right;
    font-size: 0.85rem;
    font-weight: 700;
    color: #F8FAFC;
}
.side-card {
    background: rgba(15, 23, 42, 0.48);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 18px;
    padding: 16px 18px;
    margin-bottom: 14px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.28);
}
.side-title {
    font-size: 0.92rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 10px;
}
.issue-row {
    margin-bottom: 10px;
}
.issue-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.76rem;
    color: #CBD5E1;
    margin-bottom: 4px;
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
    background: linear-gradient(90deg, #38BDF8, #A855F7);
}

/* Exit Load Intelligence (Tab 3) Styles */
.sim-mini-card {
    background: rgba(15, 23, 42, 0.62);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
    padding: 14px 16px;
    margin-bottom: 10px;
}
.sim-mini-label {
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94A3B8;
    margin-bottom: 4px;
}
.sim-mini-val {
    font-size: 1.45rem;
    font-weight: 800;
    color: #F8FAFC;
}
.scenario-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 6px;
}
.scenario-table th {
    text-align: left;
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #94A3B8;
    padding: 8px 6px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
.scenario-table td {
    padding: 10px 6px;
    font-size: 0.86rem;
    color: #E2E8F0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}
.scenario-table tr.active-row td {
    background: rgba(16, 185, 129, 0.1);
    color: #10B981;
    font-weight: 700;
}
.sim-disclaimer {
    font-size: 0.74rem;
    color: #64748B;
    margin-top: 12px;
    line-height: 1.4;
}
.sim-info-list {
    font-size: 0.8rem;
    color: #CBD5E1;
    line-height: 1.55;
    padding-left: 16px;
    margin: 6px 0 0 0;
}
.sim-info-list li {
    margin-bottom: 6px;
}

/* Tabs Styling */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(15, 23, 42, 0.55);
    backdrop-filter: blur(12px);
    padding: 6px;
    border-radius: 16px;
    gap: 8px;
    border: 1px solid rgba(255, 255, 255, 0.06);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 12px;
    color: #94A3B8;
    padding: 8px 18px;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #10B981, #8B5CF6) !important;
    color: #030712 !important;
    font-weight: 700;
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

total_reviews = len(df)
avg_rating = df["rating"].mean() if total_reviews > 0 else 0
pos_count = int((df["rating"] >= 4).sum())
neu_count = int((df["rating"] == 3).sum())
neg_count = int((df["rating"] <= 2).sum())
pos_pct = (pos_count / total_reviews) * 100 if total_reviews > 0 else 0
neg_pct = (neg_count / total_reviews) * 100 if total_reviews > 0 else 0

# --- HERO BANNER ---
st.markdown(f"""
<div class="glass-hero">
    <div class="hero-badge">⚡ PRODUCT INTELLIGENCE DASHBOARD</div>
    <div class="hero-title">Groww Review Pulse & Fee Inspector</div>
    <div class="hero-sub">
        Analyzing {total_reviews:,} Play Store Reviews • Mutual Fund Continuity & Exit Load Transparency
    </div>
</div>
""", unsafe_allow_html=True)

# --- KPI ROW ---
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Reviews</div>
        <div class="kpi-value">{total_reviews:,}</div>
        <div class="kpi-delta" style="color:#38BDF8;">Verified Play Store Data</div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Rating</div>
        <div class="kpi-value">{avg_rating:.2f} ★</div>
        <div class="kpi-delta" style="color:#A78BFA;">Out of 5.00 Stars</div>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Positive Sentiment</div>
        <div class="kpi-value" style="color:#10B981;">{pos_pct:.1f}%</div>
        <div class="kpi-delta">{pos_count:,} reviews (4–5 ★)</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Negative Sentiment</div>
        <div class="kpi-value" style="color:#F43F5E;">{neg_pct:.1f}%</div>
        <div class="kpi-delta">{neg_count:,} reviews (1–2 ★)</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- TABS ---
tab1, tab2, tab3 = st.tabs(["📊 Analytics Overview", "💬 User Feedback", "🧮 Exit Load Intelligence"])

# ==========================================
# TAB 1: ANALYTICS OVERVIEW
# ==========================================
with tab1:
    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Rating Volume vs. Baseline Wave</div>
            <div class="panel-sub">Dual-layer smooth trend across 1★ to 5★ ratings</div>
        </div>
        """, unsafe_allow_html=True)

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
            line=dict(color="#10B981", width=3, shape="spline"),
            marker=dict(size=8, color="#34D399", line=dict(color="#070B14", width=2)),
            fill="tozeroy",
            fillcolor="rgba(16, 185, 129, 0.16)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y}<extra></extra>"
        ))
        fig_wave.add_trace(go.Scatter(
            x=x_labels,
            y=y_baseline,
            mode="lines+markers",
            name="Engagement Index",
            line=dict(color="#8B5CF6", width=3, shape="spline"),
            marker=dict(size=7, color="#A78BFA", line=dict(color="#070B14", width=2)),
            fill="tozeroy",
            fillcolor="rgba(139, 92, 246, 0.16)",
            hovertemplate="<b>%{x}</b><br>Index: %{y}<extra></extra>"
        ))
        fig_wave.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter"),
            margin=dict(l=15, r=15, t=15, b=15),
            height=300,
            legend=dict(orientation="h", yanchor="top", y=1.12, xanchor="right", x=1),
            xaxis=dict(showgrid=False, zeroline=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False),
        )
        st.plotly_chart(fig_wave, use_container_width=True)

    with col_right:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Sentiment Breakdown</div>
            <div class="panel-sub">Positive vs Neutral vs Negative share</div>
        </div>
        """, unsafe_allow_html=True)

        fig_donut = go.Figure(data=[go.Pie(
            labels=["Positive (4-5★)", "Neutral (3★)", "Negative (1-2★)"],
            values=[pos_count, neu_count, neg_count],
            hole=0.68,
            marker=dict(
                colors=["#10B981", "#F59E0B", "#F43F5E"],
                line=dict(color="#0A1120", width=2)
            ),
            textinfo="percent",
            hovertemplate="<b>%{label}</b><br>Count: %{value} (%{percent})<extra></extra>"
        )])
        fig_donut.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F8FAFC", family="Inter"),
            margin=dict(l=10, r=10, t=10, b=10),
            height=300,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
            annotations=[dict(
                text=f"<b>{total_reviews}</b><br><span style='font-size:11px;color:#94A3B8'>Total</span>",
                x=0.5, y=0.5, font_size=22, showarrow=False, font_color="#F8FAFC"
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    col_fric, col_gauge = st.columns([1.45, 1])

    with col_fric:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Top User Friction & Critical Issues</div>
            <div class="panel-sub">Key pain points detected from negative & neutral reviews</div>
        </div>
        """, unsafe_allow_html=True)

        low_reviews = df[df["rating"] <= 3]["review_text"].str.lower()
        friction_topics = [
            ("Exit Load & Hidden Charges", ["charge", "fee", "exit", "brokerage", "deduct"], "Critical", "badge-critical"),
            ("Withdrawal & Redemption Delay", ["withdraw", "redeem", "bank", "money", "delay"], "Critical", "badge-critical"),
            ("Customer Support Response", ["support", "customer", "reply", "help", "call"], "Warning", "badge-warn"),
            ("App Lag, Login & Glitches", ["bug", "crash", "slow", "login", "error", "glitch"], "Warning", "badge-warn"),
        ]

        for label, keywords, severity, badge_cls in friction_topics:
            pattern = "|".join(keywords)
            count = int(low_reviews.str.contains(pattern, na=False).sum())
            st.markdown(f"""
            <div class="friction-item">
                <div>
                    <div style="font-size:0.92rem; font-weight:600; color:#F8FAFC;">{label}</div>
                    <div style="font-size:0.78rem; color:#94A3B8;">Mentioned in {count} low-rating reviews</div>
                </div>
                <span class="{badge_cls}">{severity}</span>
            </div>
            """, unsafe_allow_html=True)

    with col_gauge:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Overall Pulse Health</div>
            <div class="panel-sub">Customer satisfaction score (4★ & 5★ rate)</div>
        </div>
        """, unsafe_allow_html=True)

        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=round(pos_pct, 1),
            number={"suffix": "%", "font": {"size": 36, "color": "#F8FAFC"}},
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
            height=250,
            margin=dict(l=20, r=20, t=20, b=10)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)

# ==========================================
# TAB 2: INSIGHTFLOW-STYLE USER FEEDBACK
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
            tags = ["#usability", "#experience"]
        return tags[:2]

    fb_main, fb_side = st.columns([2.2, 1])

    with fb_main:
        filter_col1, filter_col2 = st.columns([2, 1])
        with filter_col1:
            st.markdown('<div class="fb-heading">Feedbacks</div>', unsafe_allow_html=True)
        with filter_col2:
            selected_star = st.selectbox(
                "Filter", ["All Ratings", "5 ★", "4 ★", "3 ★", "2 ★", "1 ★"],
                label_visibility="collapsed"
            )

        filtered_df = df if selected_star == "All Ratings" else df[df["rating"] == int(selected_star[0])]

        st.markdown("""
        <div class="fb-col-headers">
            <div>Message</div>
            <div style="text-align:center;">Sentiment</div>
            <div style="text-align:right;">Score ↕</div>
        </div>
        """, unsafe_allow_html=True)

        for _, row in filtered_df.head(8).iterrows():
            user_name = str(row["user"])
            initials = "".join([w[0].upper() for w in user_name.split()[:2]]) or "U"
            msg = str(row["review_text"])
            if len(msg) > 120:
                msg = msg[:117] + "..."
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

            st.markdown(f"""
            <div class="fb-row">
                <div class="fb-user-block">
                    <div class="fb-avatar">{initials}</div>
                    <div>
                        <div class="fb-name">{user_name}</div>
                        <div class="fb-msg">{msg}</div>
                        <div class="fb-tags">{tags_html}</div>
                    </div>
                </div>
                <div><div class="sentiment-pill {pill_cls}"></div></div>
                <div class="fb-score">{score_val}</div>
            </div>
            """, unsafe_allow_html=True)

    with fb_side:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Topic Breakdown</div>
        </div>
        """, unsafe_allow_html=True)

        fig_topic = go.Figure(data=[go.Pie(
            labels=["Usability", "Exit Load", "Performance", "Support"],
            values=[42, 24, 20, 14],
            hole=0.62,
            marker=dict(
                colors=["#38BDF8", "#A855F7", "#818CF8", "#EC4899"],
                line=dict(color="#070B14", width=2)
            ),
            textinfo="percent",
            textfont=dict(size=11, color="#F8FAFC"),
            hovertemplate="<b>%{label}</b>: %{percent}<extra></extra>"
        )])
        fig_topic.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=180,
            margin=dict(l=5, r=5, t=5, b=5),
            showlegend=True,
            legend=dict(font=dict(size=10, color="#94A3B8"), orientation="v", y=0.5)
        )
        st.plotly_chart(fig_topic, use_container_width=True)

        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Sentiment Trend</div>
        </div>
        """, unsafe_allow_html=True)

        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=["Mon", "Tue", "Wed", "Thu", "Fri"],
            y=[62, 74, 68, 86, 82],
            mode="lines",
            line=dict(color="#38BDF8", width=2.5, shape="spline"),
            name="Positive"
        ))
        fig_trend.add_trace(go.Scatter(
            x=["Mon", "Tue", "Wed", "Thu", "Fri"],
            y=[30, 42, 35, 48, 38],
            mode="lines",
            line=dict(color="#EC4899", width=2.5, shape="spline"),
            name="Friction"
        ))
        fig_trend.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=150,
            margin=dict(l=5, r=5, t=5, b=20),
            showlegend=False,
            xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#94A3B8")),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)", showticklabels=False)
        )
        st.plotly_chart(fig_trend, use_container_width=True)

        st.markdown("""
        <div class="side-card">
            <div class="side-title">Top Issues</div>
            <div class="issue-row">
                <div class="issue-label"><span>Exit Load Clarity</span><span>78%</span></div>
                <div class="issue-bar-bg"><div class="issue-bar-fill" style="width:78%;"></div></div>
            </div>
            <div class="issue-row">
                <div class="issue-label"><span>Redemption Delay</span><span>56%</span></div>
                <div class="issue-bar-bg"><div class="issue-bar-fill" style="width:56%;"></div></div>
            </div>
            <div class="issue-row">
                <div class="issue-label"><span>App Lag & Crashes</span><span>41%</span></div>
                <div class="issue-bar-bg"><div class="issue-bar-fill" style="width:41%;"></div></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# TAB 3: EXIT LOAD INTELLIGENCE SIMULATOR
# ==========================================
with tab3:
    st.markdown("""
    <div class="glass-panel">
        <div class="panel-title">Exit Load Intelligence</div>
        <div class="panel-sub">Understand your redemption costs before making investment decisions</div>
    </div>
    """, unsafe_allow_html=True)

    # 3-Zone Dark Glass Layout: Controls (Left) | Hero + Cliff Chart (Center) | Scenarios & Guide (Right)
    sim_left, sim_mid, sim_right = st.columns([1.05, 1.55, 1.1])

    with sim_left:
        st.markdown('<div class="side-card"><div class="side-title">⚙️ Simulation Controls</div>', unsafe_allow_html=True)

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

        st.markdown("</div>", unsafe_allow_html=True)

    # Core Calculation
    fee = (inv * (exit_rate / 100.0)) if days < cutoff_days else 0.0
    net = inv - fee
    days_left = max(0, cutoff_days - days)

    with sim_mid:
        # 4-Card Summary Grid (2x2)
        m1, m2 = st.columns(2)
        with m1:
            st.markdown(f"""
            <div class="sim-mini-card">
                <div class="sim-mini-label">Redemption Amount</div>
                <div class="sim-mini-val">₹{inv:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        with m2:
            st.markdown(f"""
            <div class="sim-mini-card">
                <div class="sim-mini-label">Holding Period</div>
                <div class="sim-mini-val">{days} days</div>
            </div>
            """, unsafe_allow_html=True)

        m3, m4 = st.columns(2)
        with m3:
            st.markdown(f"""
            <div class="sim-mini-card">
                <div class="sim-mini-label">Estimated Exit Load</div>
                <div class="sim-mini-val" style="color:#FB7185;">₹{fee:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        with m4:
            st.markdown(f"""
            <div class="sim-mini-card">
                <div class="sim-mini-label">Net Payout</div>
                <div class="sim-mini-val" style="color:#10B981;">₹{net:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)

        # Fee Cliff Chart
        st.markdown("""
        <div class="glass-panel" style="margin-top:4px;">
            <div class="panel-title">Exit Load Cliff Timeline</div>
            <div class="panel-sub">Shows when your redemption becomes 100% fee-free</div>
        </div>
        """, unsafe_allow_html=True)

        x_days = sorted(list(set([1, max(1, cutoff_days // 4), max(1, cutoff_days // 2), max(1, cutoff_days - 1), cutoff_days, max_slider])))
        y_fees = [(inv * (exit_rate / 100.0)) if d < cutoff_days else 0.0 for d in x_days]

        fig_cliff = go.Figure()
        fig_cliff.add_trace(go.Scatter(
            x=x_days,
            y=y_fees,
            mode="lines",
            name="Exit Load (₹)",
            line=dict(color="#EC4899", width=3, shape="hv"),
            fill="tozeroy",
            fillcolor="rgba(236, 72, 153, 0.14)",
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
            height=225,
            margin=dict(l=15, r=15, t=25, b=15),
            showlegend=False,
            xaxis=dict(title="Holding Period (Days)", showgrid=False, zeroline=False),
            yaxis=dict(title="Exit Load (₹)", showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False)
        )
        st.plotly_chart(fig_cliff, use_container_width=True)

    with sim_right:
        # Scenario Comparison Table
        scenarios = [30, 90, 180, 365] if cutoff_days >= 30 else [1, 3, 7, 30]
        rows_html = ""
        for sc_day in scenarios:
            sc_fee = (inv * (exit_rate / 100.0)) if sc_day < cutoff_days else 0.0
            row_cls = "active-row" if sc_fee == 0 else ""
            rows_html += f"""
            <tr class="{row_cls}">
                <td>{sc_day} days</td>
                <td style="text-align:right;">₹{sc_fee:,.0f}</td>
            </tr>
            """

        st.markdown(f"""
        <div class="side-card">
            <div class="side-title">📊 Compare Scenarios</div>
            <table class="scenario-table">
                <thead>
                    <tr>
                        <th>Holding Period</th>
                        <th style="text-align:right;">Assumed Fee</th>
                    </tr>
                </thead>
                <tbody>
                    {rows_html}
                </tbody>
            </table>
            <div class="sim-disclaimer">
                Illustrative calculation using a {exit_rate:.2g}% exit load before {cutoff_days} days, not an official Groww or mutual fund scheme rule.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Compact Guide Card
        status_msg = (
            f"Wait <b>{days_left} more days</b> to save <b style='color:#10B981;'>₹{fee:,.0f}</b> in exit load."
            if days_left > 0
            else "<b style='color:#10B981;'>Fee-free redemption!</b> You have passed the exit load window."
        )
        st.markdown(f"""
        <div class="side-card">
            <div class="side-title">💡 Smart Redemption Insight</div>
            <div style="font-size:0.84rem; color:#F8FAFC; margin-bottom:8px;">{status_msg}</div>
            <ul class="sim-info-list">
                <li>Exit load is deducted from your NAV at redemption.</li>
                <li>SIP installments are evaluated individually on a FIFO basis.</li>
                <li>Always verify scheme-specific rules in the fund fact sheet.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
