"""Pure formatting helpers for the chat tool-use explanation."""


def _short_reason(reason):
    text = " ".join(str(reason).split())
    return text if len(text) <= 100 else text[:97].rstrip() + "..."


def _count_items(groups):
    if not isinstance(groups, list):
        return 0

    count = 0
    for group in groups:
        if isinstance(group, dict) and isinstance(group.get("items"), list):
            count += len(group["items"])
        elif isinstance(group, str):
            count += 1
    return count


def _rejected(reason):
    return {
        "kind": "rejected",
        "summary": f"Tool request rejected: {_short_reason(reason)}",
    }


def format_tool_summary(tool):
    """Return user-friendly summary data for one recorded tool call."""
    if not isinstance(tool, dict):
        return _rejected("invalid tool result")

    name = tool.get("name")
    arguments = tool.get("arguments")
    result = tool.get("result")
    if not isinstance(result, dict):
        return _rejected("invalid tool result")
    if result.get("error"):
        return _rejected(result["error"])
    if not isinstance(arguments, dict):
        arguments = {}

    if name == "estimate_budget":
        categories = result.get("categories")
        total = result.get("total")
        if not isinstance(categories, dict) or not isinstance(total, dict):
            return _rejected("budget estimate unavailable")

        rows = [
            {
                "category": details.get("label", category),
                "low": details.get("low", ""),
                "high": details.get("high", ""),
                "total": False,
            }
            for category, details in categories.items()
            if isinstance(details, dict)
        ]
        rows.append(
            {
                "category": "Total",
                "low": total.get("low", ""),
                "high": total.get("high", ""),
                "total": True,
            }
        )
        activity = arguments.get("activity", result.get("activity", ""))
        days = arguments.get("days", "")
        people = arguments.get("people", "")
        return {
            "kind": "budget",
            "summary": f"Budget calculator · {activity} · {days} days · {people} people",
            "rows": rows,
            "caption": (
                "Calculated by the app from estimate data, not by the AI. "
                "Prices are estimates."
            ),
        }

    if name == "get_gear_checklist":
        activity = result.get("activity", arguments.get("activity", ""))
        essentials = _count_items(result.get("essentials"))
        optional = _count_items(result.get("optional"))
        return {
            "kind": "gear",
            "summary": f"Gear checklist · {activity}",
            "detail": (
                f"{essentials} essential and {optional} optional items from the "
                "app's checklist data."
            ),
        }

    if name == "assess_readiness":
        score = result.get("score", "Unavailable")
        maximum = result.get("maximum_score")
        score_text = f"{score}/{maximum}" if maximum is not None else str(score)
        return {
            "kind": "readiness",
            "summary": "Readiness check",
            "detail": f"Level: {result.get('level', 'Unavailable')} · Score: {score_text}",
        }

    return _rejected("unknown tool")
