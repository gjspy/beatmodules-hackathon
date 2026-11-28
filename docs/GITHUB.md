# Connect to the shared GitHub repository

Use the **actual SIGNAL 2D URL** supplied by the integration lead. The earlier practice repository is a rehearsal only. Everyone uses their own GitHub account and clone.

## Teammate · join once

1. Sign in to GitHub in your own browser. Open the team's invitation and click **Accept invitation**. Open the repository page to confirm access.
2. On the repository page, click **Code → HTTPS** and copy the clone URL.
3. In a terminal opened at the parent folder where you want your code, run the commands below. Replace `OWNER/REPO` with the team's values. Work from this clone for team contributions.

```sh
git clone https://github.com/OWNER/REPO.git signal-2d
cd signal-2d
git status --short --branch
git remote -v
```

If Git prompts to sign in through Git Credential Manager, follow the browser sign-in. If HTTPS auth is unavailable or Git prompts for a password, use the official [GitHub CLI](https://cli.github.com/) or [GitHub's credential guidance](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git). For GitHub CLI, run `gh auth login --hostname github.com --git-protocol https --web`, finish the browser approval privately, then use `gh auth setup-git` if you need to configure Git for the CLI. Device codes belong in GitHub's browser flow. Account passwords belong in the sign-in page. [GitHub cloning guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)

4. Confirm your Git author name and email. Set missing values locally in the clone. Your verified address or your GitHub noreply address from **Settings → Emails** links the commit to your account.

```sh
git config --local user.name "Your name"
git config --local user.email "Your verified address"
```

5. In the clone, run the matching [setup commands](SETUP.md) again to create its own virtual environment. Open the coordination issue from the team card and read your assigned ticket.

## Pair in VS Code

[Live Share](LIVE-SHARE.md) lets guests work in one host's current checkout. The pair uses one feature branch and one pull request. Keep GitHub issues and PRs as the lasting record, and your own clone for independent work.

## Teammate · first branch and PR

Wait for the integration lead to give you the merged scaffold SHA and confirm the paths in your issue. Replace `BASE_SHA`, `ROLE`, and `SHORT_TASK` with the agreed values. Use your own feature branch.

```sh
git fetch origin --prune
git switch -c role/ROLE/SHORT_TASK BASE_SHA
git status --short --branch
```

Make and test one change. Stage your actual files by name. Review the staged diff before committing, then push your feature branch when authorised. Open a pull request to `main` on GitHub.

```sh
git add your/changed_file.py
git diff --cached --stat
git diff --cached
git commit -m "Describe the change"
git push -u origin role/ROLE/SHORT_TASK
```

A human reviewer checks the pull request and verifies its tests. Once merged, return to your clean main checkout with `git switch main` and `git pull --ff-only origin main`. Start each next task from its agreed SHA.

Use this PR summary:

```text
Issue and owner:
Branch and base SHA:
Files changed:
How to try it:
Checks run and results:
Shared contract changes:
Known gaps or blockers:
```

If you see a conflict, stop and tell the file owner. You can abort your own unfinished normal merge using `git merge --abort`; preserve the existing branch and changes. Let the integration lead coordinate any shared-file edits.

## Integration lead · create or connect

- If the team already has a private SIGNAL 2D repo, verify its owner, branch and contents. Put the approved kit and scaffold through that repo's normal branch and PR workflow.
- For a new empty repo, create **Private** on GitHub. If you intend to publish a prepared local initial commit, leave remote README, gitignore and licence initialization unchecked. Verify the destination before adding `origin` and pushing. [Add existing local code to GitHub](https://docs.github.com/en/repositories/creating-and-managing-repositories/adding-locally-hosted-code-to-github)
- Under **Settings → Collaborators → Add people**, invite each of the other three members by their verified username. Ask each to accept and confirm the repo opens. [GitHub collaborator guide](https://docs.github.com/en/account-and-profile/how-tos/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository)

For the new empty repository only, open the approved extracted kit as a fresh folder and use this sequence. If the folder already has Git history or an origin, review it first and use the existing-repository workflow above.

```sh
git init -b main
git config --local user.name "Your name"
git config --local user.email "Your verified address"
git add .gitignore AGENTS.md CLAUDE.md README.md TEAM-CARD.md requirements.txt docs prompts scripts
git diff --cached --stat
git diff --cached
git commit -m "Add SIGNAL 2D team planning kit"
git remote add origin https://github.com/OWNER/REPO.git
git remote -v
git push -u origin main
```

This first push creates the planning baseline. Build the actual game scaffold via a reviewed feature PR, then post its merged SHA before the other roles branch.

- Create one coordination issue using [the team card](../TEAM-CARD.md), then one issue per assigned workstream. Put the real repo and issue links in the team card. Review and merge a shared scaffold first, then post its exact SHA.
- Keep `main` green and publish through small reviewed PRs. The four assigned branches each have a single human owner even when an agent helps. For shared edits, the integration lead records the change, confirms with affected owners, and updates the baseline.
