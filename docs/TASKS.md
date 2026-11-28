# Four workstreams and six-hour schedule

Assign one human to each workstream. Humans can pair with teammates using [VS Code Live Share](LIVE-SHARE.md) or use coding agents. The integration lead agrees the shared contract and merges reviewed PRs.

| Owner | Owns | First issue and acceptance |
| --- | --- | --- |
| Integration and rules · project owner | `signal_game/__main__.py`, `signal_game/shared/`, `signal_game/engine/`, `tests/engine/`, `tests/integration/`, root files and dependencies | Publish a desktop window and image-case fixture. Implement deterministic inspect, check source, hold, correct, retry, advance and restart. Tests cover correction after verification, early hold-off, and no repeat score. |
| World and maps · proposed new member 1 | `signal_game/world/`, `signal_game/assets/world/`, `tests/world/` | Block out one media lab, the four stations and the single R9-haircut child. Verify WASD/arrows, collision, interaction range and movement lock. |
| UI and accessibility · proposed original teammate | `signal_game/ui/`, `signal_game/assets/ui/`, `tests/ui/` | Build image/source comparison, article reading, scroll, source/date display and feedback against the fixture. Verify keyboard-only use, focus return, small-window readability and equivalent image descriptions. |
| Content and QA · proposed new member 2 | `signal_game/content/`, `signal_game/assets/evidence/`, `tests/content/`, `docs/PLAYTEST.md`, `docs/ATTRIBUTION.md` | Create the fictional altered/original image pair, misleading article and source schedule. Validate evidence links, harms and helpful corrections. Coordinate cross-machine playtesting and credits. |

Start with `role/integration/scaffold`, `role/world/media-lab`, `role/ui/evidence`, and `role/content/cases`. Use separate branches for later work. Update the coordination issue before swapping owners.

| Elapsed time | Exit condition |
| --- | --- |
| 0:00–0:25 | Test setup and Live Share, agree interface and fixture, publish scaffold. Record owner/base SHA. |
| 0:25–1:30 | Work in parallel on rules, stations and movement, fixture-driven UI, claims and sources. Review small PRs. |
| 1:30–2:25 | Integrate image case. Match original, identify the edit, retry after unchecked sharing and finish with a checked correction. |
| 2:25–3:25 | Integrate article case. Compare headline and body with the original schedule, correct it, and verify keyboard and restart. |
| 3:25–4:20 | Play both cases on a clean checkout and another machine if available. Fix release issues and check credits. |
| 4:20–5:00 | Polish top findings. Freeze at 5:00 or earlier if required. |
| 5:00–6:00 | Test the exact frozen deliverable, package, record a short demo if needed, rehearse and submit. |

Merge the scaffold first, then review the independent workstreams, then integrate the image case and article case in order. At each checkpoint post branch, SHA, files, test results and blocker. Keep optional cases out until both core cases pass.
