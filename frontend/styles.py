"""Clean Enterprise Design System (Light & Dark Mode) for PredictX."""

from __future__ import annotations


def get_theme_tokens(dark_mode: bool = False) -> dict[str, str]:
    """Return consistent corporate color tokens for CSS and Plotly."""
    if dark_mode:
        return {
            "bg_main": "#0B1120",
            "bg_surface": "#111827",
            "bg_subtle": "#1E293B",
            "bg_sidebar": "#070D19",
            "text_primary": "#F8FAFC",
            "text_secondary": "#94A3B8",
            "text_muted": "#64748B",
            "border": "#1E293B",
            "border_strong": "#334155",
            "accent": "#3B82F6",
            "accent_hover": "#2563EB",
            "accent_soft": "rgba(59, 130, 246, 0.14)",
            "grid": "rgba(148, 163, 184, 0.12)",
            "shadow": "0 1px 3px rgba(0, 0, 0, 0.35)",
        }
    return {
        "bg_main": "#F8FAFC",
        "bg_surface": "#FFFFFF",
        "bg_subtle": "#F1F5F9",
        "bg_sidebar": "#0F172A",
        "text_primary": "#0F172A",
        "text_secondary": "#475569",
        "text_muted": "#64748B",
        "border": "#E2E8F0",
        "border_strong": "#CBD5E1",
        "accent": "#1D4ED8",
        "accent_hover": "#1E40AF",
        "accent_soft": "rgba(29, 78, 216, 0.08)",
        "grid": "rgba(148, 163, 184, 0.22)",
        "shadow": "0 1px 3px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04)",
    }


def get_theme_css(dark_mode: bool = False) -> str:
    """Return crisp, minimal enterprise CSS for the Streamlit application."""
    t = get_theme_tokens(dark_mode)

    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            -webkit-font-smoothing: antialiased;
        }}

        /* App Canvas */
        .stApp {{
            background-color: {t["bg_main"]};
            color: {t["text_primary"]};
        }}
        .block-container {{
            padding-top: 1.5rem !important;
            padding-bottom: 2.5rem !important;
            max-width: 1420px;
        }}
        #MainMenu, footer {{
            visibility: hidden;
        }}
        header[data-testid="stHeader"] {{
            background: transparent;
        }}

        /* Corporate Sidebar */
        section[data-testid="stSidebar"] {{
            background-color: {t["bg_sidebar"]};
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }}
        section[data-testid="stSidebar"] * {{
            color: #E2E8F0 !important;
        }}
        section[data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] *,
        section[data-testid="stSidebar"] .stMultiSelect div[data-baseweb="select"] *,
        section[data-testid="stSidebar"] input {{
            color: #0F172A !important;
        }}
        section[data-testid="stSidebar"] div[role="radiogroup"] {{
            gap: 0.25rem;
        }}
        section[data-testid="stSidebar"] div[role="radiogroup"] label {{
            border-radius: 8px;
            padding: 0.48rem 0.75rem;
            border: 1px solid transparent;
            transition: background-color 0.15s ease, border-color 0.15s ease;
            font-size: 0.88rem;
            font-weight: 500;
        }}
        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
            background-color: rgba(59, 130, 246, 0.16);
            border-color: rgba(96, 165, 250, 0.28);
        }}

        /* Sidebar Brand Block */
        .px-sidebar-brand {{
            display: flex;
            align-items: center;
            gap: 0.7rem;
            padding: 0.25rem 0 0.85rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 0.9rem;
        }}
        .px-sidebar-mark {{
            width: 34px;
            height: 34px;
            border-radius: 8px;
            background: linear-gradient(135deg, #2563EB 0%, #0EA5E9 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }}
        .px-sidebar-title {{
            font-size: 1.05rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: #FFFFFF !important;
            line-height: 1.1;
        }}
        .px-sidebar-sub {{
            font-size: 0.72rem;
            color: #94A3B8 !important;
            margin-top: 2px;
        }}

        /* Top Executive Header */
        .px-header-bar {{
            background-color: {t["bg_surface"]};
            border: 1px solid {t["border"]};
            border-left: 4px solid {t["accent"]};
            border-radius: 12px;
            padding: 1.1rem 1.45rem;
            box-shadow: {t["shadow"]};
            margin-bottom: 1.25rem;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
        }}
        .px-header-title {{
            margin: 0;
            font-size: 1.38rem;
            font-weight: 700;
            letter-spacing: -0.025em;
            color: {t["text_primary"]};
        }}
        .px-header-sub {{
            margin: 0.22rem 0 0 0;
            font-size: 0.84rem;
            color: {t["text_secondary"]};
        }}
        .px-meta-group {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            flex-wrap: wrap;
        }}
        .px-meta-pill {{
            background-color: {t["bg_subtle"]};
            border: 1px solid {t["border"]};
            border-radius: 6px;
            padding: 0.3rem 0.65rem;
            font-size: 0.75rem;
            font-weight: 600;
            color: {t["text_secondary"]};
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
        }}

        /* KPI & Surface Cards */
        .px-kpi {{
            background-color: {t["bg_surface"]};
            border: 1px solid {t["border"]};
            border-radius: 10px;
            padding: 0.95rem 1.1rem;
            box-shadow: {t["shadow"]};
            margin-bottom: 0.85rem;
        }}
        .px-kpi-top {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.45rem;
        }}
        .px-kpi-label {{
            font-size: 0.73rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: {t["text_muted"]};
        }}
        .px-kpi-dot {{
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
        }}
        .px-kpi-value {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 1.55rem;
            font-weight: 600;
            color: {t["text_primary"]};
            letter-spacing: -0.02em;
            line-height: 1.2;
        }}
        .px-kpi-foot {{
            margin-top: 0.35rem;
            font-size: 0.76rem;
            color: {t["text_secondary"]};
        }}

        .px-card {{
            background-color: {t["bg_surface"]};
            border: 1px solid {t["border"]};
            border-radius: 10px;
            padding: 1rem 1.2rem;
            box-shadow: {t["shadow"]};
            margin-bottom: 0.85rem;
        }}

        /* Mini 2x3 Sensor Readout Grid */
        .px-sensor-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.55rem;
            margin-top: 0.75rem;
        }}
        .px-sensor-cell {{
            background-color: {t["bg_subtle"]};
            border: 1px solid {t["border"]};
            border-radius: 8px;
            padding: 0.55rem 0.7rem;
        }}
        .px-sensor-lbl {{
            font-size: 0.68rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: {t["text_muted"]};
            font-weight: 600;
        }}
        .px-sensor-val {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.92rem;
            font-weight: 600;
            color: {t["text_primary"]};
            margin-top: 2px;
        }}

        /* Section Header */
        .px-sec-head {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin: 0.4rem 0 0.75rem 0;
            padding-bottom: 0.45rem;
            border-bottom: 1px solid {t["border"]};
        }}
        .px-sec-title {{
            font-size: 1rem;
            font-weight: 600;
            color: {t["text_primary"]};
            letter-spacing: -0.01em;
        }}
        .px-sec-tag {{
            font-size: 0.75rem;
            font-weight: 500;
            color: {t["text_muted"]};
        }}

        /* Status Badges & Chat */
        .px-badge {{
            display: inline-block;
            padding: 0.18rem 0.6rem;
            border-radius: 6px;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.03em;
            color: #FFFFFF;
        }}
        .px-chat-q {{
            background-color: {t["accent_soft"]};
            border: 1px solid {t["border_strong"]};
            border-radius: 10px;
            padding: 0.75rem 1rem;
            margin-bottom: 0.4rem;
            font-size: 0.92rem;
            color: {t["text_primary"]};
        }}
        .px-chat-a {{
            background-color: {t["bg_surface"]};
            border: 1px solid {t["border"]};
            border-left: 3px solid {t["accent"]};
            border-radius: 10px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.85rem;
            box-shadow: {t["shadow"]};
            font-size: 0.92rem;
            color: {t["text_primary"]};
        }}

        /* Clean Button Polish */
        div.stButton > button[kind="primary"] {{
            background-color: {t["accent"]};
            border: 1px solid {t["accent"]};
            border-radius: 8px;
            font-weight: 600;
            font-size: 0.88rem;
            padding: 0.48rem 1rem;
            transition: background-color 0.15s ease;
        }}
        div.stButton > button[kind="primary"]:hover {{
            background-color: {t["accent_hover"]};
            border-color: {t["accent_hover"]};
        }}
        div.stButton > button[kind="secondary"] {{
            border-radius: 8px;
            border: 1px solid {t["border_strong"]};
            font-weight: 500;
            font-size: 0.84rem;
        }}

        @keyframes pulseLive {{
            0% {{ opacity: 0.55; }}
            50% {{ opacity: 1.0; }}
            100% {{ opacity: 0.55; }}
        }}
        .px-live-dot {{
            display: inline-block;
            width: 7px;
            height: 7px;
            background-color: #16A34A;
            border-radius: 50%;
            animation: pulseLive 2s infinite ease-in-out;
        }}
    </style>
    """
