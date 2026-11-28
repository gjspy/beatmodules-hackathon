import json
from pathlib import Path

SCENARIO_FILE = Path(__file__).parent / "content" / "scenarios.json"

CHECK_FIRST_NUDGE = (
    "Good instinct! But you haven't checked anything yet. "
    "Try one of the checks first, so you know for sure."
)


def load_scenarios():
    """Read scenarios.json and return a dict like {"fake-article": {...}, ...}."""
    with open(SCENARIO_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return {s["id"]: s for s in data["scenarios"]}


def stall_list(scenarios):
    """Short list for the town map: which stalls exist."""
    return [
        {"id": s["id"], "stall": s["stall"], "title": s["title"]}
        for s in scenarios.values()
    ]


def public_view(scenario):
    """What the player is allowed to see. Removes clues, 'safe' flags and feedback
    so nobody can find the answers using the browser's developer tools."""
    return {
        "id": scenario["id"],
        "stall": scenario["stall"],
        "type": scenario["type"],
        "title": scenario["title"],
        "content": scenario["content"],
        "image": scenario.get("image"),
        "checks": [{"id": c["id"], "label": c["label"]} for c in scenario["checks"]],
        "choices": [{"id": c["id"], "text": c["text"]} for c in scenario["choices"]],
    }


def get_clue(scenario, check_id):
    """Return the clue text for one check, or None if that check doesn't exist."""
    for check in scenario["checks"]:
        if check["id"] == check_id:
            return check["clue"]
    return None


def judge(scenario, choice_id, checks_done):
    """Decide the result of a choice.

    checks_done = list of check IDs this player has already used in this scenario.
    Returns None if the choice ID doesn't exist.

    The core rule: you only complete a scenario if you made the safe choice
    AND checked at least one thing first. Guessing right isn't enough.
    """
    choice = next((c for c in scenario["choices"] if c["id"] == choice_id), None)
    if choice is None:
        return None

    checked_first = len(checks_done) > 0

    if choice["safe"] and checked_first:
        feedback = choice["feedback"]
        complete = True
    elif choice["safe"]:
        feedback = CHECK_FIRST_NUDGE
        complete = False
    else:
        feedback = choice["feedback"]
        complete = False

    return {
        "safe": choice["safe"],
        "checked_first": checked_first,
        "complete": complete,
        "feedback": feedback,
    }