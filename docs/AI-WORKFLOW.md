# Working with agents and humans

Each human can write code, use an agent, or mix both. The issue and the branch belong to the human. Everyone follows the same README, project instructions and ownership map. Codex and other agents can use [AGENTS.md](../AGENTS.md); Claude Code can enter through [CLAUDE.md](../CLAUDE.md).

## A short loop for each ticket

1. Read the issue, check its dependencies, fetch the remote and confirm the requested branch and base SHA.
2. Write down one observable acceptance check and the paths you own. Give any agent the [team prompt](../prompts/TEAM-AGENT.md) with the exact issue and role.
3. Make one small change and run the relevant tests. Use the existing fixture and pure Python tests where possible. Inspect generated changes and remove unrelated edits before staging.
4. Review the diff, commit on the feature branch and report results. Have a teammate review the PR. Use human approval for remote writes and merging.

## Pairing in Live Share

For a shared editing session, agree on one task, one host branch and one driver. Guests can edit the host's files, so keep any independent agent tasks in separate clones or worktrees. Record who paired and which checks ran in the GitHub PR. [Live Share guide](LIVE-SHARE.md)

## Tools for this stack

| Need | Use |
| --- | --- |
| Runtime and installs | Standard CPython, built-in venv, pip, Pygame and NumPy. |
| Rule tests and lightweight diagnostics | Standard-library unittest, simple reproducible commands, and focused logs. |
| Desktop checks | Pygame app in a real window, the included setup check, optional screenshots. |
| Interface or visual feedback | A teammate reviews a run and describes the exact input and screen. For a visual comparison, use the approved local reference and record screenshot, build SHA and one or two concrete fixes. |
| Agent guidance | Built-in editing/review features, the shared prompt, and official [Python](https://docs.python.org/3.12/) and [Pygame](https://www.pygame.org/docs/) documentation. |

Optional skills can be useful if an agent already provides them. Integration can use codebase-design and TDD for the shared contract and reducer. World and UI can use a debugging skill for collision, focus and display problems. Content can use domain modelling to clarify which evidence counts as verification. A review skill can help each human check an assigned PR. The same work can be done from the issue and official docs in any editor. Avoid copying old browser-scaffold instructions into tasks. Desktop testing uses Pygame and ordinary OS windows, and the team needs only one desktop asset pipeline.

Never put GitHub credentials, local environment paths, real learner details, restricted reference images or other private data into an agent prompt, commits or screenshots. Treat generated code and suggested commands as changes the human owner should inspect before executing or publishing.
