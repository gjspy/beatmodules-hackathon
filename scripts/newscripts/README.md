# SIGNAL backend

From the checkout root, use a Python virtual environment and run:

```sh
python -m pip install -r requirements.txt
python scripts/newscripts/app.py
python -m unittest discover -s scripts/newscripts -p "test_*.py" -v
```

Open http://127.0.0.1:8000 for the team's frontend, or /teacher.html for the class summary. Use --port 4192 to run alongside another copy and --db path/to/visit.db to use separate test data. The default is scripts/newscripts/signal.db.

## Trace one player action

1. The town asks /api/scenarios for the IDs and labels. Opening a stall loads /api/scenarios/<id>. Each response contains labels and the claim text. The server keeps the clue and answer fields.
2. A source button sends the visit, stall and check IDs to /api/check. Flask validates those IDs, game_logic.py finds the matching clue, and database.py saves the check before the clue goes back.
3. A decision sends the visit, stall and choice IDs to /api/answer. SQLite supplies the checks for that exact visit and stall. game_logic.py supplies the outcome. Flask records the attempt and returns feedback.
4. The town shows a stamp when the response says complete. The teacher page adds up attempts by case. One player can retry, so the totals count attempts rather than pupils.

Flask handles browser requests. Python's built-in SQLite keeps local results across restarts. JSON lets us edit a claim without touching the rules. The visit ID is a randomly generated gameplay label. This is a local prototype using fictional data. The town and class summary use this API.
