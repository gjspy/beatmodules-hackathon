# Desktop architecture

Use a single CPython process with Pygame on the main thread. Launch the game with `python -m signal_game` from the repo root once the scaffold is merged. Standard-library `dataclasses`, `enum`, `pathlib`, and `unittest` cover the shared types, local assets, and tests. The `signal_game` package name avoids colliding with Python's `signal` module.

## Source layout

```text
signal_game/
  __main__.py      Entry point, one event loop, adapter wiring
  shared/          Frozen data types and one integration fixture
  engine/          Pure case transitions
  world/           Movement, collision, room maps, geometry, draw and interaction
  ui/              Menus, briefing, inspection, decision buttons, feedback
  content/         Case definitions, text, legal choice data
  assets/
    world/         World art, with separate collider data
    ui/            Interface artwork and fonts
    evidence/      Case art and evidence images
tests/
  engine/ world/ ui/ content/ integration/
scripts/
  check_setup.py   Runs before the game exists
```

## Interfaces to approve before branching

| Module | Proposed interface and rules |
| --- | --- |
| Shared data | Frozen `CaseDefinition`, `Evidence`, `Choice`, `Verification`, `CaseState`, `Action`, and `ObjectPlacement`. Keep immutable tuples or frozensets in state. There are no Pygame objects in shared case data. |
| Rules | `start_case(definition) -> CaseState` and `reduce_case(definition, state, action) -> CaseState`. Choices have stable IDs, feedback, an action kind and explicit prerequisites. A safe resolution requires at least one declared verification. A verification names a trusted evidence ID. |
| World | `reset(map_spec, spawn)`, `update(move_vector, dt_seconds, enabled)`, `nearby_evidence(unlocked_ids) -> str or None`, `draw(surface)`. The app calls `nearby_evidence` on interact. A reply must be within range and reachable across clear space. Ties use the object ID as a stable tiebreak. |
| UI | `handle_event(event, view_model) -> UIIntent or None` and `draw(surface, view_model)`. View model carries state, case, nearby evidence, and settings. Evidence has a media kind, readable body or description, source and date, and an optional local image path. UI sends typed intents including close, confirm, and change mute. The app decides whether a world action is allowed. |


The integration lead should commit the accepted signatures and fixture before feature branching. Use small adapters around the fixture if a workstream finishes before the real world or reducer.

The agreed immutable state should record `case_id`, `phase`, `unlocked_ids`, `inspected_ids`, `flagged_ids`, `verification_ids`, `decision_ids`, `selected_evidence_id`, and the active feedback when applicable. Track `completed_case_ids` at session level and derive the score from its size. Use stable action kinds for `start`, `open`, `close`, `flag`, `ask`, `choose`, `dismiss_feedback`, `restart_case`, and `advance`. Restarting clears the current attempt while retaining session completion credit.

### Stable fixture IDs

| Case ID | Evidence IDs | Independent verification ID |
| --- | --- | --- |
| `altered-bridge-image` | `bridge-repost`, `bridge-original` | `original-bridge-image` |
| `fair-headline` | `fair-repost`, `fair-current-schedule` | `published-fair-schedule` |

Give world stations stable IDs such as `image-post-station` and `image-archive-station`. Use evidence kinds `image`, `article`, and `source`. Store source label, publication date, body text or equivalent image description, optional local asset path, and available choices. The image fixture includes intro, explore, inspect, compare, retry, verified, and complete. Compare is a UI view of inspected evidence, with the engine still in inspection. Hold is a non-completing choice and keeps the case open. The original/source station is accessible from the start. A player can hold off sharing early and return to investigation. A verified correction can complete the case without first marking suspicion.

## Flow

```text
Intro -> Explore -> Inspect -> Explore
             |                       ^
             +---- Decision -> Feedback
                                 |
                      verified safe resolution
                                 v
                  Case complete -> Next case or Finish
```

Opening, flagging and optional questions are distinct from verification. On a verify action, the reducer checks that its trusted evidence is unlocked and inspected. Safe decisions check the recorded verification. Invalid IDs, repeated flags, locked evidence and invalid phase transitions leave state unchanged. Unsuccessful decisions offer a reason and return to exploration. Score each completed case once per session. Restart case resets current evidence, feedback, modal and spawn. Start over from the end screen resets the session.

## Desktop input and display

- Draw to a fixed **960 × 540** logical surface. Scale and letterbox into a resizable window. Convert mouse coordinates back to logical space before hit testing. Keep text pane scroll and focus visible at small sizes.
- Pump events once per frame in `__main__.py`. Use a 60 FPS cap and clamp a large frame delta before applying movement. Normalize diagonals and resolve X and Y movement against solid rectangles independently. Keep the collider separate from the sprite and art.
- Only exploration accepts movement input. Clear held keys and pending interaction on focus loss, inspect, feedback, and pause. Require a fresh keypress after closing. Escape closes the top panel first. An inspection consumes its own key event so it cannot trigger a second world action.
- Use an explicit non-timed interaction range. An obstruction check prevents opening evidence through the divider or from behind a separate wall. Show the interact prompt only when the corresponding action is available.
- Provide equivalent written descriptions for image details, visible source/date labels and keyboard scrolling. Resolve local paths from the package location using `pathlib`, so changing the working directory does not break asset lookup.

NumPy is pinned for reproducible compatibility and the environment test. Standard-library rules, ordinary Pygame surfaces, and rectangle collision keep NumPy out of the game's decision path. Keep graphics and asset imports inside desktop adapters. [Pygame quick start](https://www.pygame.org/docs/#quick-start) · [Pygame surfarray](https://www.pygame.org/docs/ref/surfarray.html)
