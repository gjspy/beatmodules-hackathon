"""Serve the town and connect browser requests to the game rules and SQLite."""
import argparse
import re
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

import database as db
import game_logic

BACKEND = Path(__file__).resolve().parent
PROJECT = BACKEND.parents[1]
SESSION_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")


def create_app(config=None):
    """Build one app. Tests can point it at their own temporary database."""
    # Only the team's frontend folder is public. Scenario answers and SQLite
    # stay in scripts/, so the browser can only see what the API chooses to send.
    app = Flask(__name__, static_folder=PROJECT / "front", static_url_path="")
    app.config.from_mapping(DB_PATH=BACKEND / "signal.db", MAX_CONTENT_LENGTH=4096)
    if config:
        app.config.update(config)

    database = app.config["DB_PATH"]
    scenarios = game_logic.load_scenarios()
    db.init_db(database)

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    @app.get("/teacher.html")
    def teacher():
        return send_from_directory(BACKEND, "teacher.html")

    @app.get("/api/scenarios")
    def list_scenarios():
        # The town uses this short list to label and place stalls by their IDs.
        return jsonify(game_logic.stall_list(scenarios))

    @app.get("/api/scenarios/<scenario_id>")
    def scenario(scenario_id):
        case = scenarios.get(scenario_id)
        if case is None:
            return jsonify(error="This stall was not found."), 404
        return jsonify(game_logic.public_view(case))

    def read_action(id_field):
        """Read the three IDs common to a check and a choice."""
        # Handle an invalid body the same way as a missing field. IDs from the
        # browser still have to match the loaded case and that case's actions.
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return None
        session_id, scenario_id, action_id = (
            data.get(key) for key in ("session_id", "scenario_id", id_field)
        )
        if not all(isinstance(value, str) for value in (session_id, scenario_id, action_id)):
            return None
        if not SESSION_ID.fullmatch(session_id) or scenario_id not in scenarios:
            return None
        return session_id, scenario_id, action_id

    @app.post("/api/check")
    def check():
        action = read_action("check_id")
        if action is not None:
            session_id, scenario_id, check_id = action
            clue = game_logic.get_clue(scenarios[scenario_id], check_id)
            if clue is not None:
                # Save the check before sending the clue. The next request can
                # then use it even if the player closes and reopens the stall.
                db.record_check(session_id, scenario_id, check_id, database)
                return jsonify(clue=clue)
        return jsonify(error="Choose a listed source for this stall."), 400

    @app.post("/api/answer")
    def answer():
        action = read_action("choice_id")
        if action is not None:
            session_id, scenario_id, choice_id = action
            # Checking a different stall or starting a new visit never gives
            # credit here. The browser sends IDs, and the server supplies facts.
            checks_done = db.get_checks(session_id, scenario_id, database)
            result = game_logic.judge(scenarios[scenario_id], choice_id, checks_done)
            if result is not None:
                db.record_answer(session_id, scenario_id, choice_id,
                                 result["safe"], result["checked_first"], database)
                return jsonify(result)
        return jsonify(error="Choose a listed action for this stall."), 400

    @app.get("/api/summary")
    def summary():
        # Show totals for classroom discussion without returning session IDs.
        return jsonify(db.get_summary(database))

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify(error="This request is too large."), 413

    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run SIGNAL on this computer.")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--db", type=Path, default=BACKEND / "signal.db")
    args = parser.parse_args()
    # The demo uses a local development server with debugging disabled.
    create_app({"DB_PATH": args.db.resolve()}).run(host="127.0.0.1", port=args.port)
