"""SIGNAL web server. Serves the game page (static/) and the API (/api/...).

Run it with:  python app.py   then open http://127.0.0.1:8000
"""

from flask import Flask, jsonify, request

import game_logic
import fake_db as db

from flask import Flask
app = Flask(__name__, static_folder="static", static_url_path="")

SCENARIOS = game_logic.load_scenarios()
db.init_db()


def error(message, status):
    """Send back a JSON error the frontend can show, e.g. {"error": "..."}."""
    return jsonify({"error": message}), status


def read_body(*required):
    """Get the JSON the frontend sent and make sure the needed fields are there.
    Returns (body, None) if OK, or (None, error_response) if something is missing."""
    body = request.get_json(silent=True) or {}
    missing = [field for field in required if not body.get(field)]
    if missing:
        return None, error(f"Missing: {', '.join(missing)}", 400)
    return body, None


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.get("/api/scenarios")
def list_scenarios():
    return jsonify(game_logic.stall_list(SCENARIOS))


@app.get("/api/scenarios/<scenario_id>")
def get_scenario(scenario_id):
    scenario = SCENARIOS.get(scenario_id)
    if scenario is None:
        return error("No scenario with that id", 404)
    return jsonify(game_logic.public_view(scenario))


@app.post("/api/check")
def do_check():
    body, problem = read_body("session_id", "scenario_id", "check_id")
    if problem:
        return problem
    scenario = SCENARIOS.get(body["scenario_id"])
    if scenario is None:
        return error("No scenario with that id", 404)
    clue = game_logic.get_clue(scenario, body["check_id"])
    if clue is None:
        return error("No check with that id", 400)
    db.record_check(body["session_id"], body["scenario_id"], body["check_id"])
    return jsonify({"clue": clue})


@app.post("/api/answer")
def do_answer():
    body, problem = read_body("session_id", "scenario_id", "choice_id")
    if problem:
        return problem
    scenario = SCENARIOS.get(body["scenario_id"])
    if scenario is None:
        return error("No scenario with that id", 404)
    checks_done = db.get_checks(body["session_id"], body["scenario_id"])
    result = game_logic.judge(scenario, body["choice_id"], checks_done)
    if result is None:
        return error("No choice with that id", 400)
    db.record_answer(body["session_id"], body["scenario_id"], body["choice_id"],
                     result["safe"], result["checked_first"])
    return jsonify(result)


@app.get("/api/summary")
def summary():
    return jsonify(db.get_summary())


if __name__ == "__main__":
    # Port 8000, not 5000: on Macs, port 5000 is taken by AirPlay Receiver.
    # extra_files: also restart automatically when scenarios.json is edited.
    app.run(debug=True, port=8000, extra_files=[str(game_logic.SCENARIO_FILE)])