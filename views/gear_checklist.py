"""Interactive, offline gear checklist for common outdoor activities."""

import streamlit as st

from core.state import init_state
from features.checklist import (
    GEAR_CATALOG,
    export_markdown,
    initialize_packed,
    is_packed,
    item_id,
    packed_counts,
    set_packed,
)

init_state()
ss = st.session_state

initialize_packed(ss)


def reset_checklist():
    activity = ss.get("checklist_activity")
    if activity not in GEAR_CATALOG:
        return
    for group, items in GEAR_CATALOG[activity].items():
        for item in items:
            stable_id = item_id(group, item["name"])
            set_packed(ss, activity, stable_id, False)
            ss.pop(f"chk_{activity}_{stable_id}", None)


def save_packed_state(activity, stable_id):
    widget_key = f"chk_{activity}_{stable_id}"
    set_packed(ss, activity, stable_id, ss.get(widget_key, False))


st.title("Gear Checklist")

activities = tuple(GEAR_CATALOG)
if "checklist_activity" not in ss:
    selected = ss.get("adventure")
    ss.checklist_activity = selected if selected in activities else activities[0]

activity = st.selectbox("Activity", activities, key="checklist_activity")
groups = GEAR_CATALOG[activity]
all_items = [
    (group, item)
    for group, items in groups.items()
    for item in items
]
completed, total = packed_counts(ss, activity)
progress = completed / total if total else 0
st.progress(progress, text=f"{completed} of {total} packed")
st.button("Reset checklist", on_click=reset_checklist)

for priority in ("essential", "optional"):
    items = [
        (group, item)
        for group, item in all_items
        if item["priority"] == priority
    ]
    st.subheader(f"{priority.title()} items")
    if not items:
        st.caption(f"No {priority.lower()} items for this activity.")
        continue

    current_group = None
    for group, item in items:
        if group != current_group:
            st.markdown(f"**{group}**")
            current_group = group
        stable_id = item_id(group, item["name"])
        st.checkbox(
            item["name"],
            value=is_packed(ss, activity, stable_id),
            key=f"chk_{activity}_{stable_id}",
            on_change=save_packed_state,
            args=(activity, stable_id),
        )

    if priority == "essential":
        st.divider()

st.download_button(
    "Download checklist (Markdown)",
    data=export_markdown(activity, ss["packed"][activity]),
    file_name=f"{activity.lower()}-gear-checklist.md",
    mime="text/markdown",
    use_container_width=True,
)
