from features.tool_display import format_tool_summary


def test_budget_tool_summary_has_friendly_line_and_right_aligned_table_rows():
    summary = format_tool_summary(
        {
            "name": "estimate_budget",
            "arguments": {"activity": "Camping", "days": 2, "people": 3},
            "result": {
                "activity": "Camping",
                "currency": "PHP",
                "categories": {
                    "transport": {
                        "label": "Transport",
                        "low": "PHP 600 ESTIMATE",
                        "high": "PHP 4,500 ESTIMATE",
                    },
                    "food_water": {
                        "label": "Food and water",
                        "low": "PHP 1,800 ESTIMATE",
                        "high": "PHP 4,800 ESTIMATE",
                    },
                },
                "total": {
                    "low": "PHP 2,400 ESTIMATE",
                    "high": "PHP 9,300 ESTIMATE",
                },
            },
        }
    )

    assert summary["summary"] == "Budget calculator · Camping · 2 days · 3 people"
    assert summary["caption"] == (
        "Calculated by the app from estimate data, not by the AI. "
        "Prices are estimates."
    )
    assert summary["rows"] == [
        {
            "category": "Transport",
            "low": "PHP 600 ESTIMATE",
            "high": "PHP 4,500 ESTIMATE",
            "total": False,
        },
        {
            "category": "Food and water",
            "low": "PHP 1,800 ESTIMATE",
            "high": "PHP 4,800 ESTIMATE",
            "total": False,
        },
        {
            "category": "Total",
            "low": "PHP 2,400 ESTIMATE",
            "high": "PHP 9,300 ESTIMATE",
            "total": True,
        },
    ]


def test_tool_error_summary_is_a_friendly_rejection():
    summary = format_tool_summary(
        {
            "name": "estimate_budget",
            "arguments": {"activity": "Camping", "days": 99, "people": 3},
            "result": {"error": "days must be an integer from 1 to 7"},
        }
    )

    assert summary == {
        "kind": "rejected",
        "summary": "Tool request rejected: days must be an integer from 1 to 7",
    }


def test_gear_summary_counts_app_checklist_items():
    summary = format_tool_summary(
        {
            "name": "get_gear_checklist",
            "arguments": {"activity": "Trekking"},
            "result": {
                "activity": "Trekking",
                "essentials": [{"group": "Food", "items": ["Water", "Snacks"]}],
                "optional": [{"group": "Safety", "items": ["Whistle"]}],
            },
        }
    )

    assert summary["summary"] == "Gear checklist · Trekking"
    assert summary["detail"] == (
        "2 essential and 1 optional items from the app's checklist data."
    )
