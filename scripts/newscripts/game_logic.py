"""Keep investigation rules separate from Flask, SQLite and the map."""
import json
from pathlib import Path

# Build the path from this file so it works when launched from the repo root.
SCENARIO_FILE = Path(__file__).resolve().parents[1] / "content" / "scenarios.json"

CHECK_FIRST_NUDGE = (
    "Pausing is a good start. Open a separate source, then try this choice again."
)


def load_scenarios():
    """Load the written cases and index them by the IDs used by the map."""
    with SCENARIO_FILE.open(encoding="utf-8") as file:
        data = json.load(file)
    return {scenario["id"]: scenario for scenario in data["scenarios"]}


def stall_list(scenarios):
    """Give the map enough information to show the available stalls."""
    return [
        {"id": scenario["id"], "stall": scenario["stall"], "title": scenario["title"]}
        for scenario in scenarios.values()
    ]


def public_view(scenario):
    """Send the player the claim and labels. Clues and outcomes stay on the server."""
    return {
        "id": scenario["id"],
        "stall": scenario["stall"],
        "type": scenario["type"],
        "title": scenario["title"],
        "content": scenario["content"],
        "image": scenario.get("image"),
        "checks": [{"id": check["id"], "label": check["label"]} for check in scenario["checks"]],
        "choices": [{"id": choice["id"], "text": choice["text"]} for choice in scenario["choices"]],
    }


def get_clue(scenario, check_id):
    """Reveal a clue only when the chosen source exists in this case."""
    for check in scenario["checks"]:
        if check["id"] == check_id:
            return check["clue"]
    return None


def judge(scenario, choice_id, checks_done):
    """Award completion when a player checks a source and makes a safe choice."""
    choice = next((choice for choice in scenario["choices"] if choice["id"] == choice_id), None)
    if choice is None:
        return None

    # A lucky guess takes the same first step as a thoughtful pause. The nudge
    # shows how to improve the decision and lets the learner try again.
    checked_first = bool(checks_done)
    safe = choice["safe"]
    return {
        "safe": safe,
        "checked_first": checked_first,
        "complete": safe and checked_first,
        "feedback": CHECK_FIRST_NUDGE if safe and not checked_first else choice["feedback"],
    }
