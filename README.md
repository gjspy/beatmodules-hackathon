# SIGNAL 2D · Start here

SIGNAL is a four-person hackathon project. Build a **2D top-down desktop detective game** in **Python and Pygame**. Players aged 11–16 play as the R9-haircut child, investigate a manipulated image and a misleading article, and learn how unchecked sharing can harm people.

This kit is the team's current plan for the approved desktop direction. It includes a runnable toolchain check and the design for the game.

## New teammate? Do these in order

1. **Unzip the kit.** Open the folder containing this README in VS Code or a terminal.
2. **Install Python and Git.** Follow only your operating system's section. The setup check opens a small window and confirms Pygame and NumPy work together. [Install and test](docs/SETUP.md)
3. **Join the real SIGNAL repository.** Accept the invitation with your own GitHub account, then clone the URL supplied by the team lead. Use your clone for team edits. [GitHub steps](docs/GITHUB.md)
4. **Set up VS Code Live Share.** Sign in with GitHub and try joining a teammate's session. [Live Share guide](docs/LIVE-SHARE.md)
5. **Pick up your assigned issue.** Review the case goals, your owned paths, and the starter contract before your first PR. [Game plan](docs/PLAN.md) · [Roles and timetable](docs/TASKS.md) · [Architecture](docs/ARCHITECTURE.md)

## What's inside

| File | Use it for |
| --- | --- |
| [Team card](TEAM-CARD.md) | Confirm the repo link, issue, baseline SHA, deadlines, and four role assignments. |
| [Asset and layout brief](docs/ASSETS.md) | Block out the media lab, single child character and evidence stations with simple shapes first. |
| [QA and release](docs/QA-RELEASE.md) | Run gameplay and accessibility checks, then prepare a clean judging handoff. |
| [AI and manual coding workflow](docs/AI-WORKFLOW.md) | Coordinate any editor or coding agent with the same rules and paths. |
| [Paste-ready agent prompt](prompts/TEAM-AGENT.md) | Give an agent a bounded task tied to an issue and an owner. |
| [Verified setup](docs/VERIFICATION.md) | See the exact environment check, dependency versions and platform coverage. |

The team baseline is standard CPython **3.12**, with **3.13** as a supported-wheel alternative after its local setup check, Pygame **2.6.1** and NumPy **2.5.5**. The game rules use plain Python so they stay independent of graphics and array-library versions. Keep the pins aligned in a single `requirements.txt`.
