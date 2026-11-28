"""TEMPORARY stand-in for database.py, so the API works before Backend 2 is done.
It keeps everything in memory, so it's wiped every time the server restarts.

When Backend 2's database.py is ready, change ONE line in app.py:
    import fake_db as db   ->   import database as db
database.py must have these same 4 functions with the same inputs/outputs.
"""

_checks = []   # each item: (session_id, scenario_id, check_id)
_answers = []  # each item: (session_id, scenario_id, choice_id, safe, checked_first)


def init_db():
    pass  # nothing to set up for the in-memory version


def record_check(session_id, scenario_id, check_id):
    _checks.append((session_id, scenario_id, check_id))


def get_checks(session_id, scenario_id):
    """Return a list of check IDs this session has used in this scenario."""
    return [c for (s, sc, c) in _checks if s == session_id and sc == scenario_id]


def record_answer(session_id, scenario_id, choice_id, safe, checked_first):
    _answers.append((session_id, scenario_id, choice_id, safe, checked_first))


def get_summary():
    """Return {scenario_id: {"attempts": n, "safe": n, "checked_first": n}}."""
    summary = {}
    for (_, scenario_id, _, safe, checked_first) in _answers:
        row = summary.setdefault(scenario_id, {"attempts": 0, "safe": 0, "checked_first": 0})
        row["attempts"] += 1
        row["safe"] += int(safe)
        row["checked_first"] += int(checked_first)
    return summary
