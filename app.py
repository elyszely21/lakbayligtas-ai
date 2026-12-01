"""LakbayLigtas AI - entry point.

Run with:  streamlit run app.py
Sets up the page, sidebar (navigation, experience level, safety note),
the safety banner, and then runs the page the user selected.
"""

from pathlib import Path

import streamlit as st

from core import config, prompts, styles, ui
from core.state import init_state


def sync_planner_experience():
    st.session_state["planner_experience"] = st.session_state["experience"]


st.set_page_config(
    page_title="LakbayLigtas AI",
    page_icon=str(Path(__file__).resolve().parent / "assets" / "logo_icon.png"),
    layout="wide",
)
init_state()
styles.inject_styles()

pages = [
    st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
    st.Page("views/adventure_planner.py", title="Adventure Planner", icon=":material/explore:"),
    st.Page("views/gear_checklist.py", title="Gear Checklist", icon=":material/backpack:"),
    st.Page("views/readiness_assessment.py", title="Readiness Assessment", icon=":material/fact_check:"),
    st.Page("views/safety_guide.py", title="Safety Guide", icon=":material/health_and_safety:"),
    st.Page("views/chat.py", title="Chat Assistant", icon=":material/chat:"),
]
page = st.navigation(pages)

with st.sidebar:
    st.selectbox(
        "Experience level",
        prompts.EXPERIENCE_LEVELS,
        key="experience",
        on_change=sync_planner_experience,
    )
    st.markdown("**Session**")
    st.caption(
        f"Messages used: {st.session_state['user_msg_count']}/"
        f"{config.get_int('MAX_USER_MESSAGES', 15)}"
    )
    ui.sidebar_safety_note()

ui.header()
page.run()
ui.disclaimer()
