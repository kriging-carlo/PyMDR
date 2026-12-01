from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="MDR Tool v1.0",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_path = Path(__file__).with_name("index.html")
html_document = html_path.read_text(encoding="utf-8-sig")

components.html(html_document, height=1400, scrolling=True)
