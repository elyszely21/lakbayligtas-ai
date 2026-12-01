"""Pure helpers for exporting conversation history."""

from datetime import date


SAFETY_REMINDER = (
    "General preparation advice only. Verify permits, fees, closures and advisories "
    "with local authorities; check PAGASA for weather."
)


def build_chat_export(messages, export_date):
    """Return a Markdown export for chat messages and the supplied date."""
    lines = [
        "# LakbayLigtas AI Chat",
        "",
        f"Date: {export_date.isoformat()}",
        "",
    ]
    headings = {"user": "You", "assistant": "LakbayLigtas AI"}

    for message in messages:
        heading = headings.get(message.get("role"))
        if heading is None:
            continue

        lines.extend((f"## {heading}", ""))
        if message.get("blocked") is True:
            lines.extend(("[blocked by input filter]", ""))
        lines.extend((message.get("content", ""), ""))

    lines.extend(("---", "", SAFETY_REMINDER, ""))
    return "\n".join(lines)
