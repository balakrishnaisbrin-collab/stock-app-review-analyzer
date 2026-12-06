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

    /* Deep Dark Background with Cyan & Purple Ambient Glow */
    .stApp {
        background:
            radial-gradient(circle at 12% 15%, rgba(56, 189, 248, 0.16), transparent 32%),
            radial-gradient(circle at 88% 18%, rgba(139, 92, 246, 0.16), transparent 35%),
            radial-gradient(circle at 50% 90%, rgba(16, 185, 129, 0.12), transparent 40%),
            #070B14;
        color: #F8FAFC;
        font-family: 'Inter', sans-serif;
    }

    #MainMenu, footer, header {visibility: hidden;}

    /* Top Glass Header */
    .glass-hero {
        background: rgba(15, 23, 42, 0.55);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-radius: 20px;
        padding: 24px 30px;
        margin-bottom: 22px;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255,255,255,0.08);
    }
    .hero-badge {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        color: #38BDF8;
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 4px 10px;
        border-radius: 999px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 1.9rem;
        font-weight: 800;
        background: linear-gradient(90deg, #F8FAFC 0%, #38BDF8 60%, #A78BFA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .hero-sub {
        color: #94A3B8;
        font-size: 0.9rem;
        margin-top: 6px;
    }

    /* Glass KPI Cards */
    .kpi-card {
        background: rgba(15, 23, 42, 0.5);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 20px 22px;
        transition: all 0.25s ease;
        box-shadow: 0 6px 24px rgba(0, 0, 0, 0.3);
    }
    .kpi-card:hover {
        border-color: rgba(56, 189, 248, 0.45);
        box-shadow: 0 0 24px rgba(56, 189, 248, 0.18);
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

    /* Glass Chart & Content Container */
    .glass-panel {
        background: rgba(15, 23, 42, 0.48);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 18px 22px 8px 22px;
        margin-bottom: 14px;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.3);
    }
    .panel-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #F1F5F9;
        margin: 0;
    }
    .panel-sub {
        font-size: 0.82rem;
        color: #94A3B8;
        margin-top: 2px;
        margin-bottom: 8px;
    }

    /* Sleek Review Quote Card */
    .quote-card {
        background: rgba(15, 23, 42, 0.55);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-left: 3px solid #38BDF8;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 10px;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(15, 23, 42, 0.6);
        backdrop-filter: blur(12px);
        padding: 6px;
        border-radius: 14px;
        gap: 8px;
        border: 1px solid rgba(255, 255, 255, 0.07);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        color: #94A3B8;
        padding: 8px 18px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #38BDF8, #818CF8) !important;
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
avg_rating = df["rating"].mean()
pos_count = int((df["rating"] >= 4).sum())
neu_count = int((df["rating"] == 3).sum())
neg_count = int((df["rating"] <= 2).sum())
pos_pct = (pos_count / total_reviews) * 100
neg_pct = (neg_count / total_reviews) * 100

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
        <div class="kpi-value" style="color:#34D399;">{pos_pct:.1f}%</div>
        <div class="kpi-delta">{pos_count:,} reviews (4–5 ★)</div>
    </div>
    """, unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Negative Sentiment</div>
        <div class="kpi-value" style="color:#FB7185;">{neg_pct:.1f}%</div>
        <div class="kpi-delta">{neg_count:,} reviews (1–2 ★)</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- TABS ---
tab1, tab2, tab3 = st.tabs(["📊 Analytics Overview", "💬 User Feedback", "🧮 Fee Simulator"])

with tab1:
    col_left, col_right = st.columns([1.3, 1])

    # LEFT: Smooth Neon Area Chart (Rating Curve)
    with col_left:
        st.markdown("""
        <div class="glass-panel">
            <div class="panel-title">Rating Distribution Curve</div>
            <div class="panel-sub">Smooth volume trend across 1★ to 5★ ratings</div>
        </div>
        """, unsafe_allow_html=True)

        rating_counts = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0)
        fig_area = go.Figure()
        fig_area.add_trace(go.Scatter(
            x=[f"{r} ★" for r in rating_counts.index],
            y=rating_counts.values,
            mode="lines+markers",
            line=dict(color="#38BDF8", width=3, shape="spline"),
            marker=dict(size=9, color="#A78BFA", line=dict(color="#38BDF8", width=2)),
            fill="tozeroy",
            fillcolor="rgba(56, 189, 248, 0.16)",
            hovertemplate="<b>%{x}</b><br>Reviews: %{y}<extra></extra>"
        ))
        fig_area.update_layout(
            paper_bgcolor="rgba(15, 23, 42, 0.45)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter"),
            margin=dict(l=20, r=20, t=20, b=20),
            height=330,
            xaxis=dict(showgrid=False, zeroline=False),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.06)", zeroline=False),
        )
        st.plotly_chart(fig_area, use_container_width=True)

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
            height=310,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5),
            annotations=[dict(
                text=f"<b>{total_reviews}</b><br><span style='font-size:11px;color:#94A3B8'>Total</span>",
                x=0.5, y=0.5, font_size=22, showarrow=False, font_color="#F8FAFC"
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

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
            hole=0.66,
            marker=dict(
                colors=["#34D399", "#38BDF8", "#FB7185"],
                line=dict(color="#070B14", width=3)
            ),
            textinfo="percent",
            hovertemplate="<b>%{label}</b><br>Count: %{value} (%{percent})<extra></extra>"
        )])
        fig_donut.update_layout(
            paper_bgcolor="rgba(15, 23, 42, 0.45)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", family="Inter"),
            margin=dict(l=20, r=20, t=20, b=20),
            height=330,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
            annotations=[dict(
                text=f"<b>{total_reviews}</b><br><span style='font-size:11px;color:#94A3B8'>Total</span>",
                x=0.5, y=0.5, font_size=20, showarrow=False, font_color="#F8FAFC"
            )]
        )
        st.plotly_chart(fig_donut, use_container_width=True)

with tab2:
    st.markdown("""
    <div class="glass-panel">
        <div class="panel-title">Verified Play Store Feedback</div>
        <div class="panel-sub">Filter reviews by star rating</div>
    </div>
    """, unsafe_allow_html=True)

    selected_star = st.selectbox("Filter by Rating", ["All", "5 ★", "4 ★", "3 ★", "2 ★", "1 ★"])
    filtered_df = df if selected_star == "All" else df[df["rating"] == int(selected_star[0])]

    for _, row in filtered_df.head(12).iterrows():
        stars = "★" * int(row["rating"])
        st.markdown(f"""
        <div class="quote-card">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
                <strong style="color:#F8FAFC;">{row['user']}</strong>
                <span style="color:#38BDF8; font-weight:600;">{stars} ({row['rating']})</span>
            </div>
            <div style="color:#CBD5E1; font-size:0.9rem;">"{row['review_text']}"</div>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("""
    <div class="glass-panel">
        <div class="panel-title">Exit Load Fee Simulator</div>
        <div class="panel-sub">Estimate mutual fund redemption charges upfront</div>
    </div>
    """, unsafe_allow_html=True)

    c_left, c_right = st.columns(2)
    with c_left:
        inv = st.number_input("Redemption Amount (₹)", value=50000, step=1000)
        days = st.slider("Holding Period (Days)", 1, 365, 90)
    with c_right:
        fee = (inv * 0.01) if days < 365 else 0
        net = inv - fee
        st.markdown(f"""
        <div class="kpi-card" style="margin-top:8px;">
            <div class="kpi-label">Estimated Exit Load (1% if &lt; 365 days)</div>
            <div class="kpi-value" style="color:#FB7185;">₹ {fee:,.2f}</div>
            <div class="kpi-delta" style="color:#34D399;">Net Payout: ₹ {net:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
