"""Streamlit wrapper for the carbon box model.

The model runs entirely in the browser (JavaScript), so this app just serves the two
pages built by box_model/web/build_page.py: the interactive model (index.html) and the
presentation (presentation.html).  Run locally with:  streamlit run streamlit_app.py
"""
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent
PAGES = {"Interactive model": "index.html", "Presentation": "presentation.html"}

st.set_page_config(page_title="Where does our CO₂ go?", page_icon="🌍", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("<style>.block-container{padding:3.2rem 0.5rem 0;max-width:100%}</style>", unsafe_allow_html=True)

default = 1 if st.query_params.get("page") == "presentation" else 0
choice = st.radio("Page", list(PAGES), index=default, horizontal=True, label_visibility="collapsed")
st.query_params["page"] = "presentation" if choice == "Presentation" else "model"


@st.cache_data
def load(name: str) -> str:
    html = (ROOT / name).read_text(encoding="utf-8")
    # the two pages link to each other by file name; inside Streamlit the radio buttons above switch
    # pages instead, so those links are removed
    html = re.sub(r'<a [^>]*href="(presentation|index)\.html"[^>]*>.*?</a>', "", html, flags=re.S)
    return html


components.html(load(PAGES[choice]), height=900, scrolling=True)
