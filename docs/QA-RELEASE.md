# QA and release checklist

Run the toolchain check on each target OS first. After the scaffold adds the game entry point and test packages, run these from the project root using the repo's virtual environment.

| Check | Windows PowerShell | macOS / Linux |
| --- | --- | --- |
| Dependencies | `.\.venv\Scripts\python.exe -m pip check` | `./.venv/bin/python -m pip check` |
| Toolchain | `.\.venv\Scripts\python.exe scripts\check_setup.py` | `./.venv/bin/python scripts/check_setup.py` |
| Game tests | `.\.venv\Scripts\python.exe -m unittest discover -s tests` | `./.venv/bin/python -m unittest discover -s tests` |
| Launch | `.\.venv\Scripts\python.exe -m signal_game` | `./.venv/bin/python -m signal_game` |

Use `__init__.py` in test subdirectories so Python 3.12 discovery can recurse into them. Pure engine tests run without Pygame, NumPy or a display. Add an SDL dummy-display test for app wiring where useful. Test actual movement and keyboard behaviour in a real desktop window before release.

## Minimum automated checks

- Engine tests pass for direct trusted verification, unsafe feedback and retry, attempted success before checking, repeated flags/actions, missing IDs, locked evidence, case advance, restart and score once per case.
- Content tests confirm unique per-case IDs, all cross-references exist, each playable case has an initially reachable verification path, each claim has a traceable primary source, and each image has a written equivalent.
- World tests cover diagonal speed, collision geometry, range/obstruction and moved or resized input transforms. A keyboard-only run confirms focus is visible, movement stops on modal open and Escape restores control.
- Setup validation confirms Pygame displays text and interchanges RGB pixels with pinned NumPy. Compare views stay usable with a missing image through its equivalent description.

## Manual release gates

- Play both cases. In Case 1 match the image to its dated original, deliberately share unchecked once, see the harm explained, retry, and publish the supported correction. In Case 2 compare headline, body and the primary schedule, withhold the repost and complete through a checked correction. Verify that early hold-off lets you continue investigating and completion requires checking. Restart and replay from the end screen.
- Try a keyboard-only session. Use both movement key sets, E, Tab, Enter/Space and Escape. Close a panel while holding a movement key. Switch away and back and check no key stays held. Try clicking a control after resizing the window and check its visible bounds match its click area.
- Try a small supported window and a larger one. Check comparison, image descriptions, article scroll, source/date labels, visible focus, and reachable buttons. Run the whole game in silence.
- Confirm the game launches with network disconnected **after** its dependencies are installed. Make sure no asset references point to a teammate's local absolute paths. Use a clean checkout and real desktop on the judging OS when available.
- Confirm credits, fictional names, accurate trust lesson, and the organiser's deadline and accepted format. Get a human review of the final commit.

## Handoff

1. Freeze the reviewed commit. Record its SHA, Python series, dependency pins, tested OS, exact launch steps, any known issues, and credits.
2. Use the organiser's accepted submission form. For a source ZIP, include the game package, approved assets, README, requirements, and credits. Leave out the virtual environment, caches, credentials, and local references. If the judging machine cannot download dependencies, ask which offline submission method is supported and test it on the target OS.
3. Extract the exact candidate release to a fresh location, test its documented launch, and keep a local backup. If the event asks for a demo, record 45–60 seconds showing movement, evidence, a trusted check, and feedback.
4. Explain the independent verification lesson and accessibility steps in the pitch. Report known limitations honestly.

### Optional offline dependency folder

If the event accepts bundled dependency wheels, prepare these on a machine with the same OS, architecture and Python series as the judging computer. Use the project virtual environment's interpreter in place of `python`.

```sh
python -m pip download --only-binary=:all: --dest wheelhouse -r requirements.txt
python -m pip install --no-index --find-links wheelhouse --only-binary=:all: -r requirements.txt
```

Test the second command in a fresh judging-machine environment with networking disconnected. Keep the wheel folder in the allowed release bundle or as a separately approved handoff.
