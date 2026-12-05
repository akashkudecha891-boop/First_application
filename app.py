from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Textile Calculator",
    page_icon="🧵",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 100%;
            padding: 0;
        }

        header[data-testid="stHeader"] {
            display: none;
        }

        iframe {
            display: block;
            border: 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

ui_path = Path(__file__).parent / "textile_calculator.html"
components.html(ui_path.read_text(encoding="utf-8"), height=1200, scrolling=True)
