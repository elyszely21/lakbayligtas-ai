"""Small shared UI pieces (header and safety banner) used on every page."""

import base64
from pathlib import Path

import streamlit as st


def header():
    with st.container(key="app-header"):
        logo_col, help_col = st.columns([7, 1.2], vertical_alignment="center")
        logo_path = Path(__file__).resolve().parents[1] / "assets" / "logo.png"
        logo_data = base64.b64encode(logo_path.read_bytes()).decode("ascii")
        with logo_col:
            st.markdown(
                f'<img class="brand-logo" src="data:image/png;base64,{logo_data}" '
                'alt="LakbayLigtas AI logo">',
                unsafe_allow_html=True,
            )
        with help_col:
            with st.popover("Help", use_container_width=True):
                st.markdown("### How to use LakbayLigtas AI")
                st.write(
                    "Choose a page from the sidebar, enter your trip details, and use "
                    "Chat Assistant for outdoor-preparation questions. Verify current "
                    "conditions and requirements with official local sources."
                )


def disclaimer():
    st.markdown(
        """
        <div class="safety-notice">
          <svg class="safety-notice-icon" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2.5 20 5.7v5.6c0 5-3.4 8.7-8 10.2-4.6-1.5-8-5.2-8-10.2V5.7l8-3.2Zm0 2.1L6 7v4.3c0 3.9 2.5 6.8 6 8.1 3.5-1.3 6-4.2 6-8.1V7l-6-2.4Z"/>
            <path d="m10.5 14.8-2.3-2.3-1.4 1.4 3.7 3.7 6.7-6.7-1.4-1.4-5.3 5.3Z"/>
          </svg>
          <span class="safety-notice-text">LakbayLigtas AI provides general preparation advice
            only; it has no live weather or trail data. All prices are ESTIMATES. Verify
            permits and advisories with the local tourism office / site management, and
            check PAGASA for weather.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sidebar_safety_note():
    st.caption(
        "In an emergency, contact local emergency services or local authorities. "
        "This app cannot call for help."
    )
