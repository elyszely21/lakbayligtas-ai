"""Validated, local-only functions available to the chat assistant."""

import json

from features.budget import estimate_budget as calculate_budget
from features.checklist import GEAR_CATALOG


ACTIVITIES = ("Hiking", "Camping", "Trekking", "Sightseeing")

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "estimate_budget",
            "description": "Use this for any budget numbers; never invent prices yourself.",
            "parameters": {
                "type": "object",
                "properties": {
                    "activity": {
                        "type": "string",
                        "enum": list(ACTIVITIES),
                        "description": "The planned activity.",
                    },
                    "days": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 7,
                        "description": "Trip length in days.",
                    },
                    "people": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 20,
                        "description": "Number of people in the group.",
                    },
                },
                "required": ["activity", "days", "people"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_gear_checklist",
            "description": (
                "Get the static essential and optional gear checklist for an activity, "
                "including responsible travel / Leave No Trace items."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "activity": {
                        "type": "string",
                        "enum": list(ACTIVITIES),
                        "description": "The planned activity.",
                    },
                },
                "required": ["activity"],
                "additionalProperties": False,
            },
        },
    },
]


def _validate_object(arguments, required):
    if not isinstance(arguments, dict):
        raise ValueError("arguments must be a JSON object")
    missing = required - set(arguments)
    if missing:
        raise ValueError(f"missing required argument(s): {', '.join(sorted(missing))}")
    extra = set(arguments) - required
    if extra:
        raise ValueError(f"unexpected argument(s): {', '.join(sorted(extra))}")


def _validate_activity(activity):
    if activity not in ACTIVITIES:
        raise ValueError("activity must be Hiking, Camping, Trekking, or Sightseeing")


def estimate_budget(activity, days, people):
    """Return local per-category and total PHP estimates for a trip."""
    _validate_activity(activity)
    if isinstance(days, bool) or not isinstance(days, int) or not 1 <= days <= 7:
        raise ValueError("days must be an integer from 1 to 7")
    if isinstance(people, bool) or not isinstance(people, int) or not 1 <= people <= 20:
        raise ValueError("people must be an integer from 1 to 20")

    estimate = calculate_budget(people=people, days=days)
    categories = {}
    for key, details in estimate.items():
        if key == "total":
            continue
        categories[key] = {
            "label": details["label"],
            "low": f"PHP {details['low']:,} ESTIMATE",
            "high": f"PHP {details['high']:,} ESTIMATE",
        }

    total = estimate["total"]
    return {
        "activity": activity,
        "currency": "PHP",
        "categories": categories,
        "total": {
            "low": f"PHP {total['low']:,} ESTIMATE",
            "high": f"PHP {total['high']:,} ESTIMATE",
        },
    }


def get_gear_checklist(activity):
    """Return the catalog's essentials and optional gear for one activity."""
    _validate_activity(activity)

    grouped = {"essentials": [], "optional": []}
    for group, items in GEAR_CATALOG[activity].items():
        for priority, section in (
            ("essential", "essentials"),
            ("optional", "optional"),
        ):
            names = [
                item["name"] for item in items if item["priority"] == priority
            ]
            if names:
                grouped[section].append({"group": group, "items": names})

    return {"activity": activity, **grouped}


def _estimate_budget_tool(arguments):
    required = {"activity", "days", "people"}
    _validate_object(arguments, required)
    return estimate_budget(
        activity=arguments["activity"],
        days=arguments["days"],
        people=arguments["people"],
    )


def _get_gear_checklist_tool(arguments):
    _validate_object(arguments, {"activity"})
    return get_gear_checklist(activity=arguments["activity"])


def _parse_arguments(arguments):
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            raise ValueError("arguments must contain valid JSON") from None
    return arguments


TOOL_FUNCTIONS = {
    "estimate_budget": _estimate_budget_tool,
    "get_gear_checklist": _get_gear_checklist_tool,
}


def execute_tool(name, arguments):
    """Run one whitelisted tool after validating its name and JSON arguments."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        return {"error": "unknown tool"}

    try:
        parsed_arguments = _parse_arguments(arguments)
        return function(parsed_arguments)
    except ValueError as error:
        return {"error": str(error)}
