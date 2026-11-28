# SIGNAL · Riverside

Help Leo investigate fictional articles, shop listings and photos before deciding what to share or do. SIGNAL is a 2D browser game for ages 11–16. Python runs the rules locally and the browser displays the town.

## Play locally

Install [Python 3.12](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads), then open a terminal:

```sh
git clone https://github.com/gjspy/beatmodules-hackathon.git
cd beatmodules-hackathon
```

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/newscripts/app.py
```

**macOS or Linux**

```sh
python3.12 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python scripts/newscripts/app.py
```

Open [the game](http://127.0.0.1:8000/) or [the teacher summary](http://127.0.0.1:8000/teacher.html) on the same computer. Keep the terminal open while playing. GitHub hosts the source and guides. The Flask server runs on your computer.

Hold WASD or the arrow keys to walk. Press **E** near a highlighted stall or tap a stall directly. Check a source, make a choice, and try again if needed. Reduce motion is available in the town. Play again starts a fresh visit.

## Understand the code

- [Presentation run sheet](SIGNAL-PRESENTATION.md) gives Alex and Aryas the live pitch and has optional Q&A notes for George and Jack.

- [Full judge walkthrough](SIGNAL-JUDGE-WALKTHROUGH.md) explains the game, the files, the design decisions and what to demonstrate.
- [Backend README](scripts/newscripts/README.md) traces a player action through Flask, the rules and SQLite.
- [Integration and test record](SIGNAL-PROGRESS.md) records what was tested and what remains to verify.

Run the backend tests with the virtual environment's Python:

```sh
python -m unittest discover -s scripts/newscripts -p "test_*.py" -v
```
