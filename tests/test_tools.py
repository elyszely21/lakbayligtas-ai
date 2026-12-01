from features.tools import execute_tool


def test_budget_tool_uses_calculator_and_labels_all_amounts_as_estimates():
    result = execute_tool(
        "estimate_budget",
        {"activity": "Hiking", "days": 2, "people": 1},
    )

    assert result["activity"] == "Hiking"
    assert result["categories"]["transport"]["low"] == "PHP 200 ESTIMATE"
    assert result["categories"]["food_water"]["high"] == "PHP 1,600 ESTIMATE"
    assert result["categories"]["gear_rental"]["low"] == "PHP 0 ESTIMATE"
    assert result["total"] == {
        "low": "PHP 900 ESTIMATE",
        "high": "PHP 6,000 ESTIMATE",
    }


def test_gear_tool_returns_essentials_optionals_and_leave_no_trace_items():
    result = execute_tool("get_gear_checklist", '{"activity": "Hiking"}')
    all_names = [
        item
        for section in result["essentials"] + result["optional"]
        for item in section["items"]
    ]

    assert result["activity"] == "Hiking"
    assert "Reusable water bottle" in all_names
    assert "Emergency bivy or shelter" in all_names
    assert "Bag for packing out all rubbish" in all_names
    assert "Stay on marked trails" in all_names


def test_tool_rejects_invalid_days_activity_and_unknown_tool():
    invalid_days = execute_tool(
        "estimate_budget",
        {"activity": "Hiking", "days": 99, "people": 1},
    )
    invalid_activity = execute_tool(
        "estimate_budget",
        {"activity": "Mountaineering", "days": 2, "people": 1},
    )
    unknown_tool = execute_tool("invent_prices", {})

    assert "days must be an integer from 1 to 7" in invalid_days["error"]
    assert "activity must be" in invalid_activity["error"]
    assert unknown_tool == {"error": "unknown tool"}


def test_tool_rejects_non_integer_and_unexpected_arguments():
    invalid_people = execute_tool(
        "estimate_budget",
        {"activity": "Hiking", "days": 2, "people": True},
    )
    extra_argument = execute_tool(
        "get_gear_checklist",
        {"activity": "Camping", "destination": "Cebu"},
    )

    assert "people must be an integer from 1 to 20" in invalid_people["error"]
    assert "unexpected argument" in extra_argument["error"]
