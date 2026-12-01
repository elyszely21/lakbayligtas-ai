"""Chat assistant (wireframe Screen 2).

Every typed message goes through the defense pipeline:
input filter -> random token + XML wrap -> system prompt + sandwich reminder
-> LLM -> output check.
"""

from datetime import date

import streamlit as st

from core import config, pipeline, security
from core.state import init_state
from features.export import build_chat_export
from features.tool_display import format_tool_summary

init_state()
ss = st.session_state

MAX_MESSAGES = config.get_int("MAX_USER_MESSAGES", 15)

WELCOME = (
    "Hi, I'm **LakbayLigtas AI**, your outdoor preparation assistant. 🥾\n\n"
    "Tell me where you want to go, what activity you have in mind, and how much "
    "experience you have, and I'll help with a plan, a packing checklist, a budget "
    "estimate, or a readiness check."
)

STARTERS = [
    "Plan my first hike",
    "What should I pack?",
    "Estimate my budget",
    "Am I ready for a trek?",
    "Budget-friendly trip",
]


def queue_prompt(text):
    ss.pending_prompt = text


def clear_chat():
    ss.messages = []
    ss.token = security.new_session_token()


def _budget_table_markdown(rows):
    lines = ["| Category | Low | High |", "|:--|--:|--:|"]
    for row in rows:
        category = str(row["category"]).replace("|", r"\|")
        low = str(row["low"]).replace("|", r"\|")
        high = str(row["high"]).replace("|", r"\|")
        if row["total"]:
            lines.append(f"| **{category}** | **{low}** | **{high}** |")
        else:
            lines.append(f"| {category} | {low} | {high} |")
    return "\n".join(lines)


def _show_tools_used(tools_used, key_prefix):
    with st.expander("How this answer was made", expanded=False):
        for index, tool in enumerate(tools_used):
            summary = format_tool_summary(tool)
            st.markdown(summary["summary"])
            if summary["kind"] == "budget":
                st.markdown(_budget_table_markdown(summary["rows"]))
                st.caption(summary["caption"])
            elif summary.get("detail"):
                st.write(summary["detail"])

            if st.toggle(
                "Show technical details",
                value=False,
                key=f"tool_details_{key_prefix}_{index}",
            ):
                st.json(
                    {
                        "arguments": tool.get("arguments"),
                        "result": tool.get("result"),
                    }
                )


def show_message(msg, message_index=None):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("note"):
            st.caption(msg["note"])
        if msg.get("tools_used"):
            _show_tools_used(msg["tools_used"], f"history_{message_index}")


def handle(prompt):
    check = security.check_input(prompt)
    if check.reason == "empty":
        return

    with st.chat_message("user"):
        st.markdown(prompt)

    # Defense 1: input filtering. Blocked messages never reach the LLM.
    if not check.ok:
        if check.reason == "too_long":
            reply = f"Your message is too long. Please keep it under {security.MAX_INPUT_CHARS} characters."
            note = "🛡️ Blocked by input validation (message too long)."
        else:
            reply = security.REFUSAL_MESSAGE
            note = "🛡️ Blocked by the input filter (possible prompt-injection attempt). Nothing was sent to the AI."
        user_msg = {"role": "user", "content": prompt, "blocked": True, "note": ""}
        bot_msg = {"role": "assistant", "content": reply, "blocked": True, "note": note}
        ss.messages += [user_msg, bot_msg]
        show_message(bot_msg)
        return

    if ss.user_msg_count >= MAX_MESSAGES:
        st.warning(
            f"You have reached the limit of {MAX_MESSAGES} messages for this session. "
            "Refresh the page to start a new session."
        )
        return

    history = [
        {"role": m["role"], "content": m["content"]}
        for m in ss.messages
        if not m.get("blocked")
    ]
    history.append({"role": "user", "content": check.cleaned})
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = pipeline.ask_history_with_tools(
                history,
                ss.token,
                ss.experience,
            )
        if result.called:
            ss.user_msg_count += 1
            ss.total_ak += result.estimated_ak
        if not result.ok:
            st.error(result.error + " Your message was not sent, so please try again.")
            return

        reply = result.text
        note = "🛡️ The reply was replaced by the output check." if result.output_blocked else ""
        st.markdown(reply)
        if note:
            st.caption(note)
        if result.tools_used:
            _show_tools_used(result.tools_used, f"current_{ss.user_msg_count}")

    ss.messages.append({"role": "user", "content": check.cleaned, "blocked": False, "note": ""})
    ss.messages.append(
        {
            "role": "assistant",
            "content": reply,
            "blocked": False,
            "note": note,
            "tools_used": result.tools_used,
        }
    )


with st.container(key="chat_header"):
    top_left, title_col, top_right = st.columns(
        [0.7, 4, 1], vertical_alignment="center"
    )
    with top_left.container(key="chat-avatar"):
        st.markdown("AI")
    title_col.markdown("### LakbayLigtas AI")
    title_col.caption("Your outdoor preparation assistant")
    top_right.button("Clear chat", on_click=clear_chat, use_container_width=True)

for index, message in enumerate(ss.messages):
    show_message(message, index)

if not ss.messages:
    with st.chat_message("assistant"):
        st.markdown(WELCOME)
    with st.container(key="chat_starters"):
        st.caption("Suggested conversation starters")
        cols = st.columns(len(STARTERS))
        for col, text in zip(cols, STARTERS):
            col.button(
                text,
                key=f"starter_{text}",
                on_click=queue_prompt,
                args=(text,),
                use_container_width=True,
            )

typed = st.chat_input("Type your message here...", max_chars=security.MAX_INPUT_CHARS)
prompt = typed or ss.pop("pending_prompt", None)
if prompt:
    handle(prompt)

if ss.messages:
    st.download_button(
        "Download chat",
        data=build_chat_export(ss.messages, date.today()),
        file_name="lakbayligtas_chat.md",
        mime="text/markdown",
    )

with st.container(key="chat_usage"):
    st.caption(
        f"Messages used: {ss.user_msg_count}/{MAX_MESSAGES} · "
        f"Estimated credits used this session: {ss.total_ak:.1f} AK"
    )
