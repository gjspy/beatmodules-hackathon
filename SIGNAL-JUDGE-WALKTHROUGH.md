# SIGNAL judge walkthrough

Use this beside the code during the demo. The main path to practise is opening News Stand, choosing before checking, opening the school update, and trying the same choice again. Let one person show the map and another trace the request. Say which decisions and checks you personally made.

Use the [two-speaker run sheet](SIGNAL-PRESENTATION.md) for the live pitch.

## What the game teaches

Leo investigates fictional claims before deciding what to share or do. The player practises finding a source separate from the original claim and using it to make a safer decision. They can apply that process to an article, a shop listing and a misleading photo caption. There is no timer. A wrong choice explains a consequence and leaves the player free to try again.

Show this on Photo Board. The repost and the earlier gallery use the exact same photo. The earlier date and film-prop caption change what the image can support. This is a demonstration of tracing context. Pixels alone cannot prove whether a claim is false or AI-generated.

## Start and demo

From your clone or extracted GitHub ZIP, follow README.md to install Flask and launch the app. The default URL is http://127.0.0.1:8000. Open the URL and the teacher view on the same computer. Use a fresh demo database if you want a clean summary.

1. Walk towards News Stand with WASD. When it highlights, press E. Show the headline that appears.
2. Pick “Hold the story and share the school’s update” right away. Explain why the guidance asks for a source and the stamp stays empty.
3. Open the school’s update. Read the short clue and choose the same answer. The stamp fills.
4. Trace the Photo Board image and compare it with the earlier gallery. Move to Trainer Shop and verify the seller through the official source.
5. Close the last stall to show the recap. Open Teacher summary and explain what “checked first” means. Show Play again if asked how a visit resets.

## The whole path in one minute

> The town knows each stall by a stable case ID. Pressing E opens the closest reachable stall and asks Flask for that ID’s claim. When I press a source button, Flask checks the visit, case and source IDs, gets the clue and saves the source check in SQLite. When I choose an answer, Flask gets the checks for this visit and case and asks the rules module to decide the outcome. The rules award a stamp when a safe choice follows at least one check. The app stores the attempt and sends feedback. The browser displays that result, and the teacher page adds up attempts by case.

## Files and the decisions behind them

| File in the shared repository | What it does | Why we put it here |
| --- | --- | --- |
| `front/index.html` | Defines the town, controls, passport and dialogs. | Real buttons work with click, touch and keyboard. Native dialogs handle Escape and keep focus inside while open. |
| `front/demo/game.css` | Positions the map art, highlights a nearby stall and animates walking, clues and stamps. | Presentation can change without touching movement or scoring. Labels, outlines and ticks carry meaning alongside colour. |
| `front/demo/game.js` | Tracks Leo’s position, opens stalls, sends requests and displays clues and feedback. | The browser can respond quickly to movement. The server can apply the same rule for any frontend. |
| `scripts/newscripts/app.py` | Creates Flask, serves the frontend, validates requests and connects rules to storage. | Route code explains what happens to one request. It can be exercised with Flask’s test client. |
| `scripts/newscripts/game_logic.py` | Reads the cases, creates the public view and decides outcomes. | The rules have no browser or database dependencies and can give the same result for the same inputs. |
| `scripts/newscripts/database.py` | Saves check and answer events and counts outcomes. | Python includes SQLite. A local file survives restarts and needs no database server. |
| `scripts/content/scenarios.json` | Holds the claims, check labels, clues, choices and feedback. | A writer can edit a claim or clue while keeping the rules the same. The server exposes only fields each action needs. |
| `scripts/newscripts/teacher.html` | Turns grouped counts into a readable table and percentages. | The API returns counts the table can reuse. Session IDs stay in the database. |
| `scripts/newscripts/test_api.py` | Runs requests using a disposable database. | Each test begins with clean data. Repeat the demo without altering classroom totals. |

The main game and teacher summary share the same Flask API.

## Frontend follow-through

- **Movement.** The key handlers add and remove keys from `heldKeys`. `walk` applies movement using the time since the previous frame so holding a key works smoothly across screen refresh rates. It normalises diagonal movement and limits the position to the map. `stopWalking` clears held keys when focus leaves the game or a dialog opens, so Leo stays put while reading.
- **Find the correct stall.** `paintPosition` compares the player’s position with each marker and selects the closest one in reach. It updates the highlight, the text prompt and the Open button when the nearest stall changes. The prompt announces a change of stall, so it remains quiet on ordinary movement frames.
- **Open and show a claim.** `openStall` opens the dialog immediately, then requests the selected case ID. The map pairs positions with IDs, so changing the order of the JSON cannot swap the claims. While the request loads, the dialog names the stall. If the player leaves, the late result cannot replace a different claim.
- **Show evidence and feedback.** `postAction` sends one action at a time for an open stall. `showClues` adds the source’s text and keeps it when the player revisits a stall in the same visit. At Photo Board the earlier-photo check reveals the comparison. `showAnswer` reads the server’s completion result, updates the stamps and waits for the player to close the stall before showing the recap. `updateStamps` uses a set of case IDs so the same case cannot add two stamps.
- **Include more ways to play.** The player can tap a stall directly or use Tab and Enter. Dialogs keep the exit visible and leave keyboard focus on the stall when closed. The text explains a clue or stamp even with animation disabled. Reduce motion reads the device setting and can be set in the game. These choices support more players. We have tested browser interactions without a physical tablet or a classroom accessibility study.

## Backend follow-through

| Browser action | HTTP request | What happens in Python |
| --- | --- | --- |
| Load town | `GET /api/scenarios` | `stall_list` gives the map stable IDs and labels. |
| Open News Stand | `GET /api/scenarios/fake-article` | `public_view` gives the claim, labels and optional image path. Clues and answers stay on the server. |
| Open school update | `POST /api/check` | `read_action` reads the visit, case and check IDs. `get_clue` looks inside that case. `record_check` saves the event before Flask returns the clue. |
| Choose the safe response | `POST /api/answer` | `get_checks` reads checks for the current visit and case. `judge` works out the result. `record_answer` saves the attempt, then the route returns the four outcome fields. |
| Open teacher view | `GET /api/summary` | `get_summary` groups answer rows by case and returns counts for attempts, safe choices and answers that followed a check. |

For the News Stand example, the check body contains `session_id: demo-visit`, `scenario_id: fake-article` and `check_id: school-site`. The answer body contains the same visit and case plus `choice_id: dont-share-tell`. A real game uses a randomly generated visit ID. The browser sends IDs. The server looks up the facts and decides what they mean.

`judge` returns `safe`, `checked_first`, `complete` and `feedback`. Before checking, the safe choice gives `true, false, false` and a hint. After the check, the same choice gives `true, true, true` and feedback explaining why the action helps. An unsafe choice gets constructive feedback, even if the player has already checked. Choosing a source at Trainer Shop cannot give checking credit at News Stand.

## Medium-sized decisions judges may ask about

- **Why a random visit ID?** The rules need to tell one playthrough from another. A new anonymous ID separates them without a login or pupil name. Play again creates another ID and clears the local stamps. The past attempts still count in the summary. The random ID is a gameplay label.
- **Why record a check before returning a clue?** When the player sees the clue, the server already has enough information to recognise the check on their next answer. A fresh SQLite connection is opened for each database operation, then closed. That keeps connections independent across Flask requests.
- **Why two SQLite tables?** A source check and an answer are separate actions. Their visits and case IDs let us ask whether the learner checked, and the answer rows let us count the retries. SQL placeholders pass IDs as parameter values.
- **Why show counts after a reset?** Replay clears one screen and starts a fresh visitor. The teacher view shows teaching evidence across attempts. If one pupil answers twice, the denominator grows by two attempts. It cannot tell us how many individual pupils mastered the skill.
- **Why allow one check to unlock the stamp?** One check keeps the short prototype playable and establishes the order of actions. The player can open several sources and read differing degrees of evidence. A longer version could check which source the player cites and give stronger feedback on evidence quality.
- **Why check sources rather than pick a binary label?** Learners can practise different actions when evidence is uncertain. For example, pause sharing and trace the first publication. The safe decision can be to wait, ask or verify.
- **How would we add another case?** Add a new case with a unique ID and its checks, choices and feedback to the JSON. The server discovers it automatically. For a new playable spot, the map owner gives that ID a position and appearance. A text-only edit to an existing claim needs no new map code.
- **What does a failed request look like?** Invalid or unknown action IDs are rejected. The interface tells the player to try again after a failed connection. The game stays on the same stall so the player can keep their place.
- **What was tested?** Flask tests exercised hidden clues, invalid input, retries, separation of visits and stalls, storage across restart and serving the photo. Chromium exercised held keys, the right claim in each stall, the photo comparison, recap, replay, touch and motion settings. These are focused prototype checks.
- **How do we explain AI assistance?** State which tool helped draft or implement a piece, what you personally checked or changed, and what remained for the team to review. Use the code and demo to show you can explain a decision and change it. Use actual names and contributions in the final submission.

## Two practice edits

- Backend owner. Open `game_logic.py` and locate `judge`. Predict the returned values for a safe choice with an empty check list. Play that route, then point to the line that combines `safe` and `checked_first`.
- Frontend owner. Open `front/demo/game.js` in the shared game. Change one stall position in a scratch copy, predict which part of the map will move, then show why the case ID stays the same.

## Prototype boundaries

The game runs locally with Python, Flask and SQLite and sends no requests to outside services during play. The cases, locations, galleries and shops displayed in the game are fictional. The summary supports a small demo or a facilitated classroom activity. A school rollout would need a plan for hosting, device checks and a decision on whether any results need to be kept.

## Questions from the earlier drafts

### Evidence quality across the three cases

Lateral reading means looking beyond the claim to ask who published it, what the original context was and what another source can confirm. News Stand makes the distinction concrete. An unnamed author invites a further check, while the school's own update directly addresses the date. At Trainer Shop, scarcity and payment pressure are reasons to pause. The brand's official page addresses whether the outlet is affiliated. At Photo Board, the flood report confirms a flood, while the Film Club gallery identifies the prop in the image. Each source answers a different question.

One check is enough for the prototype's completion rule. The next learning improvement would be asking players to choose or explain their strongest source. A teacher can try that as a discussion prompt now.

### How the SQL builds the teacher view

- `init_db` uses `CREATE TABLE IF NOT EXISTS` so opening the same file again preserves rows. `record_check` and `record_answer` use `INSERT` to add events and `commit()` to save them before the connection closes.
- `get_checks` uses `WHERE session_id = ? AND scenario_id = ?` to scope the lookup. `DISTINCT` returns each source ID once even if several events exist for it. The question marks pass the IDs as values separately from the query text.
- `get_summary` groups answer rows by case. `COUNT(*)` counts attempts. SQLite stores the outcome flags as 0 or 1, so `SUM(safe)` and `SUM(checked_first)` count the two behaviours independently.
- After the two-answer News Stand demo with a clean database, the response is `{"attempts": 2, "safe": 2, "checked_first": 1}`. The teacher page divides those counts by attempts and displays 100% safe and 50% checked first. Both answers can come from one person.
- The rows contain a random visit ID, case and action IDs, timestamps and answer flags. The summary returns grouped counts. There are no accounts or class separation in this local demo.
