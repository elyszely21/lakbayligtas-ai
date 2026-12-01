"""Home dashboard (wireframe Screen 1)."""

import streamlit as st

from core.state import init_state

init_state()
ss = st.session_state

ADVENTURES = {
    "Hiking": (
        "hiking",
        "Explore local trails with practical preparation for every level.",
    ),
    "Camping": (
        "camping",
        "Prepare for an overnight stay with the gear and habits you need.",
    ),
    "Trekking": (
        "landscape",
        "Plan longer routes with thoughtful preparation and a steady pace.",
    ),
    "Sightseeing": (
        "photo_camera",
        "Enjoy scenic outdoor spots with light activity and care.",
    ),
}

with st.container(key="hero"):
    st.markdown(
        '<p class="hero-eyebrow">OUTDOOR TRIP PREPARATION</p>',
        unsafe_allow_html=True,
    )
    st.markdown("# Welcome, adventurer!")
    st.markdown(
        '<p class="hero-intro">Prepare for your next outdoor trip with practical '
        "planning, gear, readiness, and safety guidance.</p>",
        unsafe_allow_html=True,
    )
    if st.button("START PLANNING", type="primary"):
        st.switch_page("views/adventure_planner.py")

st.markdown("## Choose your adventure")
cols = st.columns(4)
for col, (name, (icon, desc)) in zip(cols, ADVENTURES.items()):
    slug = name.lower()
    selected = ss.adventure == name
    with col.container(key=f"adventure_card_{slug}"):
        with st.container(key=f"adventure_icon_{slug}"):
            st.markdown(f":material/{icon}:")
        st.markdown(f"### {name}")
        with st.container(key=f"adventure_description_{slug}"):
            st.markdown(desc)
        if selected:
            with st.container(key=f"selected_badge_{slug}"):
                st.markdown(":material/check_circle: Selected")
        with st.container(key=f"adventure_select_action_{slug}"):
            if st.button("Select", key=f"select_{name}", use_container_width=True):
                ss.adventure = name
                ss.planner_adventure_type = name
                st.rerun()

st.markdown("## Quick access")
QUICK = {
    "Readiness Check": (
        "fact_check",
        "Check how prepared you are for your trip",
        "views/readiness_assessment.py",
    ),
    "Gear Checklist": (
        "backpack",
        "Tick off what to pack for your activity",
        "views/gear_checklist.py",
    ),
    "Safety Guide": (
        "health_and_safety",
        "Learn what to do in common situations",
        "views/safety_guide.py",
    ),
}
qcols = st.columns(3)
for col, (label, (icon, description, page)) in zip(qcols, QUICK.items()):
    slug = label.lower().replace(" ", "_")
    with col.container(key=f"quick_access_{slug}"):
        with st.container(key=f"quick_icon_{slug}"):
            st.markdown(f":material/{icon}:")
        st.markdown(f"### {label}")
        with st.container(key=f"quick_description_{slug}"):
            st.markdown(description)
        with st.container(key=f"quick_action_{slug}"):
            if st.button("Open", key=f"quick_{label}", use_container_width=True):
                st.switch_page(page)
