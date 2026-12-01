"""Shared CSS for the LakbayLigtas AI interface."""

import streamlit as st


def inject_styles():
    """Inject the app's visual theme and responsive component styles."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&display=swap');

        :root {
            --primary: #1B6B4F;
            --primary-dark: #0F3D2E;
            --primary-soft: #E7F2EC;
            --accent: #E8A23A;
            --bg: #F6F8F5;
            --surface: #FFFFFF;
            --border: #E3E8E2;
            --text: #1F2A24;
            --muted: #5E6B63;
            --danger: #B3261E;
            --radius-card: 12px;
            --radius-button: 10px;
            --soft-shadow: 0 1px 3px rgba(15, 61, 46, 0.08);
        }

        html, body, button, input, textarea, select {
            font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
        }
        [data-testid="stIconMaterial"] {
            font-family: "Material Symbols Rounded" !important;
            font-feature-settings: "liga";
            font-style: normal;
            font-weight: normal;
            letter-spacing: normal;
            text-transform: none;
            white-space: nowrap;
            word-wrap: normal;
            direction: ltr;
            -webkit-font-feature-settings: "liga";
            -webkit-font-smoothing: antialiased;
            font-variation-settings: "FILL" 0, "wght" 400, "GRAD" 0, "opsz" 24;
        }
        body {
            color: var(--text);
            background: var(--bg);
            font-size: 16px;
            line-height: 1.5;
        }
        [data-testid="stAppViewContainer"] { background: var(--bg); }
        [data-testid="stHeader"] { background: transparent; height: 2rem; }
        section.main > div.block-container,
        [data-testid="stAppViewBlockContainer"] {
            box-sizing: border-box;
            max-width: 1100px;
            margin: 0 auto;
            padding: 1.5rem 24px 2.5rem;
        }
        h1, .stApp h1 {
            color: var(--text);
            font-size: 32px;
            font-weight: 700;
            line-height: 1.2;
            margin: 0 0 16px;
        }
        h2, .stApp h2 {
            color: var(--text);
            font-size: 20px;
            font-weight: 600;
            line-height: 1.35;
            margin: 24px 0 12px;
        }
        h3, .stApp h3 {
            color: var(--text);
            font-size: 18px;
            font-weight: 600;
            line-height: 1.4;
        }
        [data-testid="stCaptionContainer"], .stCaption {
            color: var(--muted);
            font-size: 14px;
        }
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
        }

        .st-key-app-header {
            border-bottom: 1px solid var(--border);
            margin-bottom: 16px;
            padding-bottom: 12px;
        }
        .brand-logo {
            display: block;
            height: 56px;
            max-width: 100%;
            object-fit: contain;
            object-position: left center;
            width: auto;
        }
        .safety-notice {
            align-items: center;
            background: #FFF6E5;
            border: 1px solid #F2C97D;
            border-radius: 12px;
            box-sizing: border-box;
            color: #3D2F0B;
            display: flex;
            font-size: 14px;
            gap: 12px;
            line-height: 1.5;
            margin: 16px 0;
            min-height: 48px;
            padding: 12px 16px;
            width: 100%;
        }
        .safety-notice-icon {
            align-self: flex-start;
            fill: #3D2F0B;
            flex: 0 0 20px;
            height: 20px;
            margin-top: 2px;
            width: 20px;
        }
        .safety-notice-text {
            flex: 1;
            min-width: 0;
            overflow-wrap: anywhere;
        }

        [data-testid="stSidebar"] {
            background: var(--primary-dark);
            border-right: 1px solid #214F3F;
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span {
            color: #F1F6F2;
        }
        [data-testid="stSidebarNav"] a {
            border-radius: 8px;
            color: #E5EEE8;
            margin: 2px 8px;
            padding: 8px 10px;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: #174D3A;
            color: #FFFFFF;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: var(--primary);
            color: #FFFFFF;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] span {
            color: #FFFFFF;
        }
        [data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            background: #174D3A;
            border-color: #7A9B88;
            color: #FFFFFF;
        }
        [data-testid="stSidebar"] [data-testid="stSelectbox"] svg {
            fill: #FFFFFF;
        }
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
            color: #D4E1D8;
            font-size: 13px;
        }

        [data-testid="stButton"] > button,
        [data-testid="stFormSubmitButton"] > button,
        [data-testid="stDownloadButton"] > button {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-button);
            color: var(--text);
            font-weight: 600;
            min-height: 40px;
            transition: background-color 120ms ease, border-color 120ms ease,
                box-shadow 120ms ease, transform 120ms ease;
        }
        [data-testid="stButton"] > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover,
        [data-testid="stDownloadButton"] > button:hover {
            background: var(--primary-soft);
            border-color: var(--primary);
            color: var(--primary-dark);
        }
        [data-testid="stButton"] > button[kind="primary"],
        [data-testid="stFormSubmitButton"] > button[kind="primary"] {
            background: var(--primary);
            border-color: var(--primary);
            color: #FFFFFF;
        }
        [data-testid="stButton"] > button[kind="primary"]:hover,
        [data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {
            background: var(--primary-dark);
            border-color: var(--primary-dark);
            color: #FFFFFF;
        }
        [data-testid="stButton"] > button:focus-visible,
        [data-testid="stFormSubmitButton"] > button:focus-visible,
        [data-testid="stDownloadButton"] > button:focus-visible,
        [data-testid="stTextInput"] input:focus-visible,
        [data-testid="stTextArea"] textarea:focus-visible,
        [data-testid="stNumberInput"] input:focus-visible,
        [data-baseweb="select"]:focus-within,
        [data-testid="stChatInput"] textarea:focus-visible {
            outline: 3px solid var(--accent) !important;
            outline-offset: 2px;
            box-shadow: 0 0 0 2px var(--primary-dark);
        }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stNumberInput"] input,
        [data-baseweb="select"] > div {
            border-color: var(--border);
            border-radius: var(--radius-button);
        }
        [data-testid="stAlert"][kind="error"] {
            background: #FFF7F6;
            border: 0;
            border-left: 4px solid var(--danger);
            border-radius: 4px 10px 10px 4px;
            color: var(--danger);
            padding: 8px 12px;
        }

        .st-key-hero {
            background: linear-gradient(120deg, #0F3D2E 0%, #1B6B4F 100%);
            border-radius: 16px;
            color: #FFFFFF;
            margin-bottom: 24px;
            padding: 32px;
        }
        .st-key-hero h1, .st-key-hero p { color: #FFFFFF; }
        .st-key-hero h1 { font-size: 32px; margin: 4px 0 8px; }
        .st-key-hero .hero-eyebrow {
            color: #DCEBE1;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.1em;
            margin: 0;
        }
        .st-key-hero .hero-intro {
            color: #E7F2EC;
            font-size: 16px;
            margin: 0 0 16px;
            max-width: 650px;
        }
        .st-key-hero [data-testid="stButton"] > button {
            letter-spacing: 0.02em;
            min-width: 168px;
        }
        .st-key-hero [data-testid="stButton"] > button[kind="primary"] {
            background: #FFFFFF;
            border-color: #FFFFFF;
            color: var(--primary-dark);
        }
        .st-key-hero [data-testid="stButton"] > button[kind="primary"]:hover {
            background: var(--primary-soft);
            border-color: var(--primary-soft);
        }
        .st-key-hero [data-testid="stButton"] > button[kind="primary"] p {
            color: var(--primary-dark) !important;
        }

        [class*="st-key-adventure_card_"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
            display: flex;
            flex-direction: column;
            min-height: 292px;
            padding: 16px;
            transition: box-shadow 120ms ease, transform 120ms ease;
        }
        [class*="st-key-adventure_card_"]:hover {
            box-shadow: 0 6px 18px rgba(15, 61, 46, 0.12);
            transform: translateY(-2px);
        }
        [class*="st-key-adventure_card_"]:has([class*="st-key-selected_badge_"]) {
            background: var(--primary-soft);
            border: 2px solid var(--primary);
        }
        [class*="st-key-adventure_icon_"] {
            align-items: center;
            background: var(--primary-soft);
            border-radius: 12px;
            color: var(--primary);
            display: flex;
            height: 48px;
            justify-content: center;
            margin-bottom: 12px;
            width: 48px;
        }
        [class*="st-key-adventure_icon_"] [data-testid="stIconMaterial"] {
            color: var(--primary);
            font-size: 28px;
        }
        [class*="st-key-adventure_description_"] {
            color: var(--muted);
            min-height: 72px;
        }
        [class*="st-key-selected_badge_"] {
            background: #D2E8DA;
            border-radius: 999px;
            color: var(--primary-dark);
            font-size: 13px;
            font-weight: 600;
            padding: 3px 10px;
            width: fit-content;
        }
        [class*="st-key-selected_badge_"] [data-testid="stIconMaterial"] {
            color: var(--primary-dark);
            font-size: 16px;
            vertical-align: middle;
        }
        [class*="st-key-adventure_select_action_"] { margin-top: auto; }
        [class*="st-key-quick_access_"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
            min-height: 172px;
            padding: 16px;
        }
        [class*="st-key-quick_icon_"] {
            color: var(--primary);
            margin-bottom: 8px;
        }
        [class*="st-key-quick_icon_"] [data-testid="stIconMaterial"] {
            color: var(--primary);
            font-size: 26px;
        }
        [class*="st-key-quick_description_"] {
            color: var(--muted);
            min-height: 28px;
        }
        [class*="st-key-quick_action_"] { margin-top: 8px; }

        .st-key-chat-avatar {
            align-items: center;
            background: var(--primary);
            border-radius: 50%;
            color: #FFFFFF;
            display: flex;
            flex: 0 0 40px !important;
            font-size: 15px;
            font-weight: 700;
            height: 40px !important;
            justify-content: center;
            min-height: 40px !important;
            min-width: 40px !important;
            width: 40px !important;
        }
        .st-key-chat-avatar p { color: #FFFFFF; margin: 0; }
        [data-testid="stChatMessage"] {
            align-items: flex-start;
            background: transparent;
        }
        [data-testid="stChatMessageContent"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            flex: 0 1 auto;
            max-width: 80%;
            padding: 12px 16px;
        }
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
            justify-content: flex-start;
        }
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
            flex-direction: row-reverse;
            justify-content: flex-start;
        }
        [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
        [data-testid="stChatMessageContent"] {
            background: var(--primary-soft);
            border: 1px solid #C9DFD1;
        }
        [class*="st-key-starter_"] button {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 999px;
            color: var(--text);
            white-space: normal;
        }
        [class*="st-key-starter_"] button:hover {
            background: var(--primary-soft);
            border-color: var(--primary);
        }
        [data-testid="stChatInput"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-button);
        }
        [data-testid="stChatInput"] button {
            background: var(--primary);
            border-radius: var(--radius-button);
            color: #FFFFFF;
        }
        [data-testid="stChatInput"] button:hover {
            background: var(--primary-dark);
            color: #FFFFFF;
        }
        .st-key-chat_usage [data-testid="stCaptionContainer"] {
            color: var(--muted);
            font-size: 13px;
        }

        .st-key-planner-form, .st-key-planner-result {
            min-width: 0;
            padding: 20px;
        }
        .st-key-planner_actions { margin-top: 8px; }
        [class*="st-key-planner-result-"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            margin: 8px 0;
            padding: 12px 16px;
        }
        [class*="st-key-planner-result-"] h3,
        [class*="st-key-planner-result-"] h4 {
            margin-top: 0;
        }
        .st-key-planner_adventure_type [role="radiogroup"] {
            gap: 8px;
        }
        .st-key-planner_adventure_type [role="radiogroup"] label {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 6px 12px;
        }
        .st-key-planner_adventure_type [role="radiogroup"] label:has(input:checked) {
            background: var(--primary);
            border-color: var(--primary);
            color: #FFFFFF;
        }
        .st-key-planner_adventure_type [role="radiogroup"] label:has(input:checked) * {
            color: #FFFFFF;
        }
        [data-testid="stTable"] table {
            border-collapse: separate;
            border-spacing: 0;
            width: 100%;
        }
        [data-testid="stTable"] th {
            background: var(--bg);
            color: var(--muted);
            font-size: 13px;
        }
        [data-testid="stTable"] td:last-child,
        [data-testid="stTable"] th:last-child {
            text-align: right;
        }
        [data-testid="stTable"] tbody tr:last-child {
            background: var(--primary-soft);
            font-weight: 700;
        }
        .empty-state {
            color: var(--muted);
            padding: 16px 8px;
            text-align: center;
        }
        .empty-state [data-testid="stIconMaterial"] {
            color: var(--muted);
            display: block;
            font-size: 24px;
        }
        .st-key-planner-empty-itinerary,
        .st-key-planner-empty-budget,
        .st-key-planner-empty-before {
            color: var(--muted);
            text-align: center;
        }
        .st-key-planner-empty-itinerary [data-testid="stIconMaterial"],
        .st-key-planner-empty-budget [data-testid="stIconMaterial"],
        .st-key-planner-empty-before [data-testid="stIconMaterial"] {
            color: var(--muted);
            display: block;
            font-size: 24px;
        }

        .st-key-gear_progress {
            align-items: center;
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
            margin-bottom: 16px;
            padding: 12px 16px;
        }
        .st-key-gear_progress [data-testid="stProgressBarTrack"] {
            background: var(--primary-soft);
        }
        .st-key-gear_progress [data-testid="stProgressBarTrack"] > div {
            background: var(--primary);
        }
        .st-key-gear_essential_card,
        .st-key-gear_optional_card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
            min-height: 100%;
            padding: 16px;
        }
        [class*="st-key-gear_group_"] {
            color: var(--muted);
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.07em;
            margin: 16px 0 4px;
            text-transform: uppercase;
        }
        .st-key-readiness_form_card,
        .st-key-readiness_result_card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 16px;
            box-shadow: var(--soft-shadow);
            margin: 16px 0;
            padding: 20px;
        }
        .readiness-level {
            border-radius: 999px;
            display: inline-block;
            font-size: 16px;
            font-weight: 700;
            padding: 8px 14px;
        }
        .readiness-level-ready {
            background: #D8EEDF;
            color: #174D2D;
        }
        .readiness-level-almost {
            background: #FFF0CE;
            color: #684300;
        }
        .readiness-level-not-ready {
            background: #FCE4E1;
            color: #7A201A;
        }
        [class*="st-key-readiness_gap_"] {
            border-left: 3px solid var(--accent);
            margin: 8px 0;
            padding: 8px 12px;
        }
        .st-key-safety_answer_card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 16px;
            box-shadow: var(--soft-shadow);
            margin-top: 16px;
            padding: 20px;
        }
        [class*="st-key-safety_scenario_card_"] {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: var(--radius-card);
            box-shadow: var(--soft-shadow);
            min-height: 116px;
            padding: 12px;
        }
        [class*="st-key-safety_scenario_icon_"] {
            color: var(--primary);
            margin-bottom: 4px;
        }
        [class*="st-key-safety_scenario_icon_"] [data-testid="stIconMaterial"] {
            color: var(--primary);
            font-size: 24px;
        }
        [class*="st-key-safety_scenario_card_"] [data-testid="stButton"] {
            margin-top: auto;
        }

        @media (max-width: 767px) {
            section.main > div.block-container,
            [data-testid="stAppViewBlockContainer"] {
                padding: 16px 16px 24px;
            }
            .st-key-hero {
                border-radius: 12px;
                padding: 16px;
            }
            .st-key-hero h1 { font-size: 26px; }
            .st-key-app-header .stHorizontalBlock {
                flex-direction: row !important;
                gap: 8px;
            }
            .st-key-app-header .stHorizontalBlock > [data-testid="stColumn"]:nth-child(1) {
                flex: 1 1 auto !important;
                min-width: 0;
                width: auto !important;
            }
            .st-key-app-header .stHorizontalBlock > [data-testid="stColumn"]:nth-child(2) {
                flex: 0 0 84px !important;
                min-width: 84px;
                width: 84px !important;
            }
            .brand-logo {
                height: auto;
                max-height: 56px;
                width: 140px;
            }
            [class*="st-key-adventure_card_"],
            [class*="st-key-quick_access_"],
            .st-key-planner-form,
            .st-key-planner-result,
            .st-key-readiness_form_card,
            .st-key-readiness_result_card,
            .st-key-safety_answer_card {
                padding: 16px;
            }
            .stHorizontalBlock:has([class*="st-key-adventure_card_"]),
            .stHorizontalBlock:has([class*="st-key-quick_access_"]),
            .stHorizontalBlock:has([class*="st-key-planner-form"]),
            .stHorizontalBlock:has([class*="st-key-planner_people"]),
            .stHorizontalBlock:has([class*="st-key-planner_days"]),
            .stHorizontalBlock:has([class*="st-key-planner_budget"]),
            .stHorizontalBlock:has([class*="st-key-gear_essential_card"]),
            .stHorizontalBlock:has([class*="st-key-safety_scenario_card_"]) {
                flex-direction: column !important;
                gap: 12px;
            }
            .stHorizontalBlock:has([class*="st-key-starter_"]) {
                flex-wrap: wrap !important;
                gap: 8px;
            }
            .stHorizontalBlock:has([class*="st-key-adventure_card_"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-quick_access_"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-planner-form"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-planner_people"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-planner_days"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-planner_budget"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-gear_essential_card"]) > [data-testid="stColumn"],
            .stHorizontalBlock:has([class*="st-key-safety_scenario_card_"]) > [data-testid="stColumn"] {
                flex: 1 1 100% !important;
                min-width: 100%;
                width: 100% !important;
            }
            .st-key-planner_actions .stHorizontalBlock {
                flex-direction: column !important;
                gap: 8px;
            }
            .st-key-planner_actions .stHorizontalBlock > [data-testid="stColumn"] {
                flex: 1 1 100% !important;
                min-width: 100%;
                width: 100% !important;
            }
            .stHorizontalBlock:has([class*="st-key-starter_"]) > [data-testid="stColumn"] {
                flex: 1 1 45% !important;
                min-width: 45%;
                width: 45% !important;
            }
            [class*="st-key-adventure_card_"] { min-height: 0; }
            [class*="st-key-quick_access_"] { min-height: 0; }
            [data-testid="stChatMessage"] { max-width: 92%; }
            [class*="st-key-starter_"] button { width: 100%; }
            [data-testid="stButton"] > button,
            [data-testid="stFormSubmitButton"] > button,
            [data-testid="stDownloadButton"] > button {
                width: 100%;
            }
            .st-key-hero [data-testid="stButton"] > button,
            .st-key-gear_progress [data-testid="stButton"] > button,
            .st-key-gear_essential_card [data-testid="stButton"] > button,
            .st-key-gear_optional_card [data-testid="stButton"] > button {
                width: 100%;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
