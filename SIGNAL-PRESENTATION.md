# SIGNAL presentation run sheet

Aim for 3 minutes 30 seconds. Alex and Aryas speak. George and Jack have optional answers for questions about their work.

## Before presenting

- Open the game on the demo laptop and start a fresh visit. Open Teacher summary in a second tab on the same server.
- For a clean summary, launch a separate demo database with `python scripts/newscripts/app.py --port 8000 --db judging-demo.db` using the project's virtual environment. Choose a new filename if you already used that one. Play again clears the visit and stamps, while the teacher totals stay.
- Keep a screenshot of the News Stand stamp and the Photo Board comparison nearby. If time runs short, skip the second live stall.

## Two-speaker pitch

| Time | Speaker | On screen |
| --- | --- | --- |
| 0:00–0:40 | Alex | Town map and the learning goal |
| 0:40–1:55 | Aryas | News Stand live demo |
| 1:55–2:45 | Aryas | Backend trace and Teacher summary |
| 2:45–3:30 | Alex | Photo Board comparison, accessibility and next steps |

### Alex opens

“Think of a school rumour that looks credible because it has a picture or a lot of shares. How would you check it? SIGNAL teaches lateral reading. That means leaving the original claim and checking a separate source. We give pupils aged 11 to 16 three places to practise it. At each stall you check, decide what to do, and see the consequence.”

### Aryas demos News Stand

1. Walk up and press **E** so judges see the stall and headline match.
2. Pick **Hold the story and share the school’s update** straight away. “That’s the safer choice, and the game still asks me to check. Watch the stamp.”
3. Pick **Open the school’s update**. “The school directly says there’s no visit this Friday. That’s stronger evidence than a missing author or a popular post.”
4. Pick the same safe answer again. “This time it earns the stamp. The result changes because I found evidence.” If asked about mistakes, **Share the original story** shows constructive feedback and leaves the player free to retry.

### Aryas explains the backend

“When I open the school update, the browser sends three IDs to Flask: the visit, the stall and the source. Flask looks up the clue and records my check in SQLite. When I choose an answer, Flask reads the checks for the same visit and stall. The rules module returns whether the choice is safe, whether I checked first and whether the stall is complete. That’s what the browser uses to show the stamp.”

On **Teacher summary** say, “These are attempts. I picked the safe option twice, and only the second attempt came after a check. This tells a teacher how often checking happened before a decision. It can start a discussion about which checks helped.”

### Alex closes

“At Photo Board, the same photo has two captions. The earlier Film Club gallery explains the fin is a prop. Pupils can use the same habit with an article, an image, or a shop claiming to be an official seller. The game gives them time to read and retry. They can tap a stall, use the keyboard, or reduce motion. Our next step would be trying this with pupils, including pupils with SEND, and asking which parts of the investigation they found clear.”

## If judges ask George or Jack to speak

Use one short answer each and add what you personally made or tested.

- **George, stall prototype.** “The stall makes each claim a place you can choose to visit. Walking close highlights the next action, and a tap can open the same evidence directly. We used a familiar market layout so players can spend their attention on the claim and the sources.” Describe the prototype you actually worked on and one thing you tried.
- **Jack, art and accessibility.** “The booths have different designs and clear labels. The nearby stall gets an outline and a text prompt. The stamps also have a tick. Motion marks a reveal or a result, and players can switch it down. Those cues give players several ways to spot what changed.” Describe your own visual decision and how you checked it.

## Fast Q&A

- **Alex, how is this different from Media Manipulation?** Our main action is cross-checking a claim with a separate source before acting. A post can look convincing the whole time. The Photo Board makes the source and caption do the teaching.
- **Alex, why move away from calls and a desktop install?** Simulated impersonation calls overlapped with Double Take. Articles, listings and photos let us practise the same verification skill across formats. A browser gives us familiar buttons and a path to tablet use. The current Flask demo runs locally, and touch was checked in Chromium emulation.
- **Aryas, how do you know they learned?** The summary shows one observable behaviour: the share of attempts with a check first. It cannot show whether they understood the clue or would apply it outside the game. Ask them to name the strongest source and try the same approach at a different stall.
- **Aryas, how did you verify AI-assisted work?** Describe only the checks you personally did. The shared walkthrough links the rule and the actual test code, so you can demonstrate a request or explain an assertion. A good example is the test that proves a different stall or visit cannot borrow a check.
