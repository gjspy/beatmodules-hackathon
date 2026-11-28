"""Save fictional gameplay attempts locally with Python's built-in SQLite."""
import sqlite3
from contextlib import closing

# Each row answers a small question: what was checked, or what was chosen?
# SQLite stores booleans as integers so the teacher view can sum each column.
SCHEMA = """
CREATE TABLE IF NOT EXISTS checks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    scenario_id TEXT NOT NULL,
    check_id TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    scenario_id TEXT NOT NULL,
    choice_id TEXT NOT NULL,
    safe INTEGER NOT NULL,
    checked_first INTEGER NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
"""


def _connect(path):
    """Open a fresh connection because Flask can handle requests concurrently."""
    return sqlite3.connect(path)


def init_db(path):
    """Create missing tables and preserve rows from earlier launches."""
    with closing(_connect(path)) as conn:
        conn.executescript(SCHEMA)
        conn.commit()


def record_check(session_id, scenario_id, check_id, path):
    """Save a check under both its session and stall."""
    with closing(_connect(path)) as conn:
        # The placeholders keep IDs separate from the SQL instructions.
        conn.execute(
            "INSERT INTO checks (session_id, scenario_id, check_id) VALUES (?, ?, ?)",
            (session_id, scenario_id, check_id),
        )
        conn.commit()


def get_checks(session_id, scenario_id, path):
    """Read the unique checks the current player has opened at this stall."""
    with closing(_connect(path)) as conn:
        rows = conn.execute(
            "SELECT DISTINCT check_id FROM checks WHERE session_id = ? AND scenario_id = ?",
            (session_id, scenario_id),
        ).fetchall()
    return [row[0] for row in rows]


def record_answer(session_id, scenario_id, choice_id, safe, checked_first, path):
    """Keep each attempt so the summary can show how often checking came first."""
    with closing(_connect(path)) as conn:
        conn.execute(
            "INSERT INTO answers (session_id, scenario_id, choice_id, safe, checked_first) "
            "VALUES (?, ?, ?, ?, ?)",
            (session_id, scenario_id, choice_id, int(safe), int(checked_first)),
        )
        conn.commit()


def get_summary(path):
    """Group attempts by case. Session IDs stay in the local database."""
    with closing(_connect(path)) as conn:
        rows = conn.execute(
            "SELECT scenario_id, COUNT(*), SUM(safe), SUM(checked_first) "
            "FROM answers GROUP BY scenario_id"
        ).fetchall()
    return {
        scenario_id: {"attempts": attempts, "safe": safe, "checked_first": checked}
        for scenario_id, attempts, safe, checked in rows
    }
