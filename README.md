# SIGNAL · Riverside

Leo walks around a small market where each stall has something he might see online: a school rumour, a trainer deal or a viral photo. The game is for ages 11–16. Open a stall, check a source and decide what to do. A safe choice earns a stamp after you've checked. If you get it wrong, you can read the feedback and try again at your own pace.

We started with a game about fake phone calls that imitate someone you know. We scrapped that idea when we found out Beat Modules had already made Double Take, which covers impersonation calls and messages. We kept the part we cared about most: giving players a chance to check a claim before they trust it, share it or pay for something. At the Photo Board, for example, the same picture tells a different story once you find its original caption.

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

## How we built it

- [HTML, CSS and JavaScript](front/) run the town, movement and stall pop-ups in the browser. Plain JavaScript keeps the setup to one server and a browser.
- [Flask and the game rules](scripts/newscripts/) handle requests and decide when an answer earns a stamp. Keeping the rule in Python gives every stall the same check-first behaviour.
- [Scenario text](scripts/content/scenarios.json) lives in one file so we can edit claims and clues without changing the rules. SQLite saves checks and answers so the teacher page can show how often players checked first. It counts attempts, including retries.

## More detail

- [Presentation run sheet](SIGNAL-PRESENTATION.md) gives Alex and Aryas the live pitch and has optional Q&A notes for George and Jack.
- [Full judge walkthrough](SIGNAL-JUDGE-WALKTHROUGH.md) explains the game, the files, the design decisions and what to demonstrate.
- [Backend README](scripts/newscripts/README.md) traces a player action through Flask, the rules and SQLite.
- [Integration and test record](SIGNAL-PROGRESS.md) records what was tested and what remains to verify.

Run the backend tests with the virtual environment's Python:

```sh
python -m unittest discover -s scripts/newscripts -p "test_*.py" -v
```
