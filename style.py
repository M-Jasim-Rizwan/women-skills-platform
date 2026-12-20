import base64
from pathlib import Path

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

html, body, p, h1, h2, h3, h4, label, button, input, textarea, select {
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer,
[data-testid="stMainMenu"],
[data-testid="stAppDeployButton"],
[data-testid="stToolbarActions"],
[data-testid="stDecoration"] {
    display: none;
    visibility: hidden;
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; max-width: 1000px; }

.stApp { background: #0B1220; }
h1, h2, h3 { color: #F8FAFC; letter-spacing: -0.02em; font-weight: 800; }
hr { border-color: #263449 !important; }

/* Inputs */
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-baseweb="select"] > div {
    border-radius: 12px;
    border: 1px solid #263449;
}
[data-testid="stForm"] {
    background: #111C31;
    border: 1px solid #263449;
    border-radius: 18px;
    padding: 1.2rem;
}

/* Buttons */
.stFormSubmitButton > button {
    background: #22D3EE; color: #06202A; border: none;
    border-radius: 12px; font-weight: 700; padding: 0.55rem 1.4rem;
}
.stFormSubmitButton > button:hover { background: #67E8F9; color: #06202A; }
.stFormSubmitButton > button * { color: #06202A !important; }
.stButton > button {
    background: transparent; color: #22D3EE;
    border: 1.5px solid #22D3EE; border-radius: 12px;
    font-weight: 600; transition: all .2s;
}
.stButton > button:hover { background: #22D3EE; color: #06202A; border-color: #22D3EE; }
.stButton > button:hover * { color: #06202A !important; }

/* Metrics */
[data-testid="stMetric"] {
    background: #111C31; border: 1px solid #263449;
    padding: 1rem 1.3rem; border-radius: 16px;
}
[data-testid="stMetricValue"] { color: #22D3EE; font-weight: 700; }

/* Hero */
.hero {
    background: linear-gradient(135deg, #0F1E3A 0%, #0B3B5C 60%, #0E7490 100%);
    border: 1px solid #1E3A5F;
    color: #fff; padding: 3.2rem 2.2rem; border-radius: 22px; margin-bottom: 1.5rem;
}
.hero .badge {
    display: inline-block; background: rgba(34,211,238,0.12);
    border: 1px solid rgba(34,211,238,0.35); color: #22D3EE;
    font-family: 'JetBrains Mono', monospace;
    padding: 0.3rem 0.9rem; border-radius: 999px;
    font-size: 0.8rem; font-weight: 700; margin-bottom: 1rem;
}
.hero h1 {
    color: #fff; font-size: 2.6rem; line-height: 1.15;
    margin: 0 0 1rem 0; font-weight: 800;
}
.hero h1 span, .hero h1 em { color: #22D3EE; font-style: normal; }
.hero p { color: #CBD5E1; font-size: 1.15rem; max-width: 640px; margin: 0; }

/* Steps aur features */
.steps, .features {
    display: grid; grid-template-columns: repeat(3, 1fr);
    gap: 1rem; margin: 0.5rem 0 1rem 0;
}
.step, .feature {
    background: #111C31; border: 1px solid #263449;
    border-radius: 18px; padding: 1.4rem;
}
.step .num {
    width: 2.2rem; height: 2.2rem; border-radius: 50%;
    background: #22D3EE; color: #06202A; font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    display: flex; align-items: center; justify-content: center; margin-bottom: 0.8rem;
}
.step h3, .feature h3 { margin: 0 0 0.4rem 0; font-size: 1.1rem; }
.step p, .feature p { margin: 0; color: #94A3B8; font-size: 0.95rem; }
.feature { border-color: #1E3A5F; }

/* Top navigation */
[data-testid="stTopNavLink"],
header[data-testid="stHeader"] a {
    background: #1E293B !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    padding: 0.4rem 1rem !important;
    margin-right: 0.4rem !important;
    font-weight: 600 !important;
    transition: all .2s;
}
[data-testid="stTopNavLink"] *,
header[data-testid="stHeader"] a * { color: #E2E8F0 !important; }
[data-testid="stTopNavLink"]:hover,
header[data-testid="stHeader"] a:hover { background: #22D3EE !important; border-color: #22D3EE !important; }
[data-testid="stTopNavLink"]:hover *,
header[data-testid="stHeader"] a:hover * { color: #06202A !important; }
[data-testid="stTopNavLink"][aria-current="page"],
header[data-testid="stHeader"] a[aria-current="page"] {
    background: rgba(34,211,238,0.15) !important;
    border-color: #22D3EE !important;
}
[data-testid="stTopNavLink"][aria-current="page"] *,
header[data-testid="stHeader"] a[aria-current="page"] * { color: #22D3EE !important; }
header[data-testid="stHeader"] a:has(img) {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* Marketplace cards */
[class*="st-key-card_"] {
    background: #111C31;
    border: 1px solid #263449;
    border-radius: 18px;
    transition: transform .2s, box-shadow .2s, border-color .2s;
}
[class*="st-key-card_"]:hover {
    transform: translateY(-4px);
    border-color: #22D3EE;
    box-shadow: 0 12px 30px rgba(34,211,238,0.15);
}
.tag {
    background: rgba(34,211,238,0.12); color: #22D3EE;
    border: 1px solid rgba(34,211,238,0.3);
    font-family: 'JetBrains Mono', monospace;
    text-transform: uppercase; letter-spacing: 0.04em;
    padding: 0.15rem 0.65rem; border-radius: 999px;
    font-size: 0.72rem; font-weight: 700;
}
.loc { color: #94A3B8; font-size: 0.85rem; margin-left: 0.4rem; }
.price { font-weight: 700; color: #22D3EE; font-size: 1.15rem; margin: 0.3rem 0; }
.price span { font-weight: 400; color: #94A3B8; font-size: 0.8rem; }

@media (max-width: 768px) {
    .block-container { padding: 1rem 0.9rem 3rem; }
    .steps, .features { grid-template-columns: 1fr; }
    .hero h1 { font-size: 1.9rem; }
    .hero { padding: 2rem 1.3rem; }
    h1 { font-size: 1.7rem; }
    [data-testid="stImage"] img { height: 160px !important; }
}
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)


def hero_image_css():
    assets = Path(__file__).parent / "assets"
    for name, mime in [("hero.jpg", "jpeg"), ("hero.jpeg", "jpeg"), ("hero.png", "png")]:
        path = assets / name
        if path.exists():
            data = base64.b64encode(path.read_bytes()).decode()
            return f"""
            <style>
            .hero {{
                --hero-img: url("data:image/{mime};base64,{data}");
                background-image:
                    linear-gradient(90deg, rgba(11,18,32,0.95) 0%, rgba(11,18,32,0.75) 50%, rgba(11,18,32,0.3) 100%),
                    var(--hero-img);
                background-size: cover;
                background-position: center right;
            }}
            @media (max-width: 768px) {{
                .hero {{
                    background-image:
                        linear-gradient(rgba(11,18,32,0.88), rgba(11,18,32,0.88)),
                        var(--hero-img);
                }}
            }}
            </style>
            """
    return ""