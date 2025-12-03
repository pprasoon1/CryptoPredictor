import streamlit as st

# ─────────────────────────────────────────────────────────── helpers ──

_ACCENT   = "#3B82F6"   # blue
_PURPLE   = "#8B5CF6"
_GREEN    = "#10B981"
_RED      = "#EF4444"
_AMBER    = "#F59E0B"
_TEXT     = "#E2E8F0"
_MUTED    = "#94A3B8"
_CARD_BG  = "rgba(255,255,255,0.05)"
_BORDER   = "rgba(255,255,255,0.10)"
_BG1      = "#0F172A"
_BG2      = "#1E293B"

def apply_custom_styles():
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Base ── */
    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    .main {{
        background: linear-gradient(145deg, {_BG1} 0%, {_BG2} 100%);
    }}

    /* ── Hero Header ── */
    .hero-title {{
        font-size: 2.8rem;
        font-weight: 800;
        letter-spacing: -0.05em;
        line-height: 1.1;
        background: linear-gradient(90deg, #F8FAFC 0%, {_ACCENT} 50%, {_PURPLE} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
    }}
    .hero-sub {{
        font-size: 0.95rem;
        color: {_MUTED};
        letter-spacing: 0.03em;
    }}

    /* ── Live Badge ── */
    .live-badge {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(16,185,129,0.12);
        border: 1px solid rgba(16,185,129,0.3);
        border-radius: 100px;
        padding: 5px 14px;
        font-size: 0.78rem;
        font-weight: 600;
        color: {_GREEN};
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }}
    .live-dot {{
        width: 8px; height: 8px;
        background: {_GREEN};
        border-radius: 50%;
        box-shadow: 0 0 8px {_GREEN};
        animation: heartbeat 1.8s infinite;
    }}
    @keyframes heartbeat {{
        0%,100% {{ transform: scale(1); opacity: 1; }}
        50% {{ transform: scale(1.4); opacity: 0.6; }}
    }}

    /* ── Glass Card ── */
    .g-card {{
        background: {_CARD_BG};
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid {_BORDER};
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 0;
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }}
    .g-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 16px 40px rgba(0,0,0,0.35);
        border-color: rgba(255,255,255,0.18);
    }}
    .g-label {{
        font-size: 0.72rem;
        font-weight: 600;
        color: {_MUTED};
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 8px;
    }}
    .g-value {{
        font-size: 1.85rem;
        font-weight: 700;
        letter-spacing: -0.03em;
        color: {_TEXT};
    }}
    .g-delta-pos {{ color: {_GREEN}; font-size: 0.9rem; font-weight: 600; }}
    .g-delta-neg {{ color: {_RED};   font-size: 0.9rem; font-weight: 600; }}
    .g-delta-neu {{ color: {_MUTED}; font-size: 0.9rem; font-weight: 600; }}

    /* ── Section wrapper ── */
    .section-wrap {{
        border: 1px solid rgba(59,130,246,0.15);
        border-radius: 20px;
        padding: 28px;
        margin: 20px 0;
        background: rgba(15,23,42,0.5);
        backdrop-filter: blur(8px);
    }}

    .section-label {{
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 20px;
    }}
    .section-label .icon-badge {{
        width: 40px; height: 40px;
        display: flex; align-items: center; justify-content: center;
        border-radius: 12px;
        background: linear-gradient(135deg, {_ACCENT}, {_PURPLE});
        font-size: 1.1rem;
    }}
    .section-label .s-title {{
        font-size: 1.3rem;
        font-weight: 700;
        color: {_TEXT};
        letter-spacing: -0.025em;
    }}
    .section-label .s-sub {{
        font-size: 0.8rem;
        color: {_MUTED};
    }}

    /* ── Divider ── */
    .fancy-divider {{
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(59,130,246,0.3), transparent);
        margin: 36px 0;
    }}

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0B1120 0%, #111827 100%);
        border-right: 1px solid {_BORDER};
    }}
    [data-testid="stSidebar"] h2 {{
        background: linear-gradient(90deg, {_ACCENT}, {_PURPLE});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 1rem;
        font-weight: 700;
        letter-spacing: -0.015em;
        margin-top: 24px;
    }}
    .sidebar-section {{
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 12px;
        padding: 14px;
        margin-bottom: 12px;
    }}

    /* ── Selectbox ── */
    div[data-baseweb="select"] > div {{
        background: rgba(255,255,255,0.06) !important;
        border: 1px solid {_BORDER} !important;
        border-radius: 10px !important;
        color: white !important;
    }}

    /* ── Slider Track ── */
    div[data-testid="stSlider"] > div > div > div > div {{
        background: linear-gradient(90deg, {_ACCENT}, {_PURPLE}) !important;
    }}

    /* ── Radio ── */
    div[data-testid="stRadio"] > label > div[aria-checked="true"] {{
        border-color: {_ACCENT} !important;
        background: {_ACCENT} !important;
    }}
    div[data-testid="stRadio"] label {{ color: {_MUTED} !important; }}
    div[data-testid="stRadio"] label:hover {{ color: {_TEXT} !important; }}

    /* ── Toggles ── */
    div[data-testid="stToggle"] > label > div[aria-checked="true"] {{
        background: {_ACCENT} !important;
    }}
    div[data-testid="stToggle"] label {{ color: {_MUTED} !important; }}

    /* ── Button ── */
    .stButton>button {{
        background: linear-gradient(135deg, {_ACCENT}, {_PURPLE});
        color: white; border: none;
        border-radius: 10px;
        font-weight: 600;
        padding: 10px 24px;
        transition: all 0.2s;
    }}
    .stButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(139,92,246,0.4);
    }}

    /* ── Scrollbar ── */
    ::-webkit-scrollbar {{ width: 6px; }}
    ::-webkit-scrollbar-track {{ background: {_BG1}; }}
    ::-webkit-scrollbar-thumb {{ background: #2D3748; border-radius: 6px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: #4A5568; }}

    /* ── Info / Warning ── */
    .stAlert {{ border-radius: 12px !important; }}

    /* ── Expander ── */
    .streamlit-expanderHeader {{
        background: rgba(255,255,255,0.04) !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        color: {_TEXT} !important;
    }}

    </style>
    """, unsafe_allow_html=True)


def hero_header(coin: str):
    """Render premium hero title row."""
    st.markdown(f"""
    <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:28px;">
        <div>
            <div class="hero-title">💎 CryptoPredictor</div>
            <div class="hero-sub">Real-time analytics · AI forecasting · {coin.capitalize()} market intelligence</div>
        </div>
        <div>
            <div class="live-badge"><div class="live-dot"></div> Live Data</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def metric_card(label: str, value: str, delta: str = None, delta_positive: bool = None):
    """Render a premium glassmorphic metric card."""
    if delta is not None:
        if delta_positive is True:
            delta_html = f'<div class="g-delta-pos">▲ {delta}</div>'
        elif delta_positive is False:
            delta_html = f'<div class="g-delta-neg">▼ {delta}</div>'
        else:
            delta_html = f'<div class="g-delta-neu">{delta}</div>'
    else:
        delta_html = ""

    st.markdown(f"""
    <div class="g-card">
        <div class="g-label">{label}</div>
        <div class="g-value">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def section_block(title: str, icon: str, subtitle: str = ""):
    """Render a rich section header inside a glowing container."""
    sub_html = f'<div class="s-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(f"""
    <div class="section-label">
        <div class="icon-badge">{icon}</div>
        <div>
            <div class="s-title">{title}</div>
            {sub_html}
        </div>
    </div>
    """, unsafe_allow_html=True)


def fancy_divider():
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
