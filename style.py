import base64
from pathlib import Path

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, p, h1, h2, h3, h4, label, button, input, textarea, select {
    font-family: 'Inter', sans-serif;
}

/* Default Streamlit chrome chhupao (navigation ko chhod kar) */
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

h1, h2, h3 { color: #1F2937; letter-spacing: -0.02em; font-weight: 700; }

/* Buttons aur inputs */
.stFormSubmitButton > button {
    background: #4F46E5; color: #fff; border: none;
    border-radius: 10px; font-weight: 600; padding: 0.55rem 1.4rem;
}
.stFormSubmitButton > button:hover { background: #4338CA; color: #fff; }
.stButton > button { border-radius: 10px; font-weight: 600; }
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-baseweb="select"] > div { border-radius: 10px; }

/* Metrics */
[data-testid="stMetric"] {
    background: #F5F3FF; border: 1px solid #E4E0FB;
    padding: 1rem 1.3rem; border-radius: 14px;
}
[data-testid="stMetricValue"] { color: #4F46E5; font-weight: 700; }

/* Hero */
.hero {
    background: linear-gradient(135deg, #1E1B4B 0%, #4F46E5 100%);
    color: #fff; padding: 3.2rem 2.2rem; border-radius: 22px; margin-bottom: 1.5rem;
}
.hero .badge {
    display: inline-block; background: rgba(255,255,255,0.15);
    padding: 0.3rem 0.9rem; border-radius: 999px;
    font-size: 0.85rem; font-weight: 500; margin-bottom: 1rem;
}
.hero h1 {
    color: #fff; font-size: 2.6rem; line-height: 1.15;
    margin: 0 0 1rem 0; font-weight: 800;
}
.hero p { color: #E0E7FF; font-size: 1.15rem; max-width: 640px; margin: 0; }

/* Steps aur features */
.steps, .features {
    display: grid; grid-template-columns: repeat(3, 1fr);
    gap: 1rem; margin: 0.5rem 0 1rem 0;
}
.step, .feature {
    background: #fff; border: 1px solid #E5E7EB;
    border-radius: 16px; padding: 1.4rem;
}
.step .num {
    width: 2.2rem; height: 2.2rem; border-radius: 50%;
    background: #4F46E5; color: #fff; font-weight: 700;
    display: flex; align-items: center; justify-content: center; margin-bottom: 0.8rem;
}
.step h3, .feature h3 { margin: 0 0 0.4rem 0; font-size: 1.1rem; }
.step p, .feature p { margin: 0; color: #6B7280; font-size: 0.95rem; }
.feature { background: #F5F3FF; border: none; }

/* Top navigation buttons */
[data-testid="stTopNavLink"],
header[data-testid="stHeader"] a {
    background: #2563EB !important;
    color: #fff !important;
    border-radius: 10px !important;
    padding: 0.4rem 1rem !important;
    margin-right: 0.4rem !important;
    font-weight: 600 !important;
}
[data-testid="stTopNavLink"] *,
header[data-testid="stHeader"] a * {
    color: #fff !important;
}
[data-testid="stTopNavLink"]:hover,
header[data-testid="stHeader"] a:hover {
    background: #1D4ED8 !important;
}
/* Jo page abhi khula hai uska rang thoda gehra */
[data-testid="stTopNavLink"][aria-current="page"],
header[data-testid="stHeader"] a[aria-current="page"] {
    background: #1E3A8A !important;
}

/* Marketplace card elements */
.tag {
    background: #EEF2FF; color: #4338CA; padding: 0.15rem 0.65rem;
    border-radius: 999px; font-size: 0.8rem; font-weight: 600;
}
.loc { color: #6B7280; font-size: 0.85rem; margin-left: 0.4rem; }
.price { font-weight: 700; color: #4F46E5; font-size: 1.15rem; margin: 0.3rem 0; }
.price span { font-weight: 400; color: #6B7280; font-size: 0.8rem; }

@media (max-width: 768px) {
    .steps, .features { grid-template-columns: 1fr; }
    .hero h1 { font-size: 1.9rem; }
    .hero { padding: 2rem 1.3rem; }
}
/* ===== Polish v2 ===== */
.stApp { background: linear-gradient(180deg, #F5F3FF 0%, #FFFFFF 380px); }

/* Nav: ek hi indigo theme */
[data-testid="stTopNavLink"],
header[data-testid="stHeader"] a {
    background: #4F46E5 !important;
    box-shadow: 0 2px 6px rgba(79,70,229,0.25);
    transition: all .2s;
}
[data-testid="stTopNavLink"]:hover,
header[data-testid="stHeader"] a:hover {
    background: #4338CA !important;
}
[data-testid="stTopNavLink"][aria-current="page"],
header[data-testid="stHeader"] a[aria-current="page"] {
    background: #1E1B4B !important;
}
/* Logo wale link ko pill na banao */
header[data-testid="stHeader"] a:has(img) {
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 !important;
}

/* Listing cards */
[class*="st-key-card_"] {
    border-radius: 18px;
    background: #fff;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 10px rgba(17,24,39,0.05);
    transition: transform .2s, box-shadow .2s;
}
[class*="st-key-card_"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(79,70,229,0.18);
}

/* Buttons */
.stButton > button {
    border: 1.5px solid #4F46E5;
    color: #4F46E5;
    background: #fff;
    transition: all .2s;
}
.stButton > button:hover {
    background: #4F46E5;
    border-color: #4F46E5;
}
.stButton > button:hover * { color: #fff !important; }

/* Forms */
[data-testid="stForm"] {
    border-radius: 16px;
    background: #fff;
    border: 1px solid #E5E7EB;
    padding: 1.2rem;
}

/* Phone */
@media (max-width: 768px) {
    .block-container { padding: 1rem 0.9rem 3rem; }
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
                    linear-gradient(90deg, rgba(30,27,75,0.93) 0%, rgba(30,27,75,0.72) 50%, rgba(30,27,75,0.25) 100%),
                    var(--hero-img);
                background-size: cover;
                background-position: center right;
            }}
            @media (max-width: 768px) {{
                .hero {{
                    background-image:
                        linear-gradient(rgba(30,27,75,0.85), rgba(30,27,75,0.85)),
                        var(--hero-img);
                }}
            }}
            </style>
            """
    return ""