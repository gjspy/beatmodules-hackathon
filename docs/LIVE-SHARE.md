# Pair in VS Code with Live Share

Use **GitHub** for invitations to the project, branch history, issues and pull requests. Use **VS Code Live Share** to edit or review together in a host's current checkout. Sign in to Live Share with the same individual GitHub account you use for the project. A Live Share invite is separate from the private repository invitation.

## Everyone · install and sign in

1. Open **Visual Studio Code**. In **Extensions**, search for `MS-vsliveshare.vsliveshare` and install **Live Share** by Microsoft. Reload VS Code if prompted.
2. Open the Command Palette with **Ctrl+Shift+P** on Windows/Linux or **Cmd+Shift+P** on Mac. Run **Live Share: Sign In**, choose **GitHub**, and approve in your browser.
3. For your own coding and tests, keep a local clone and Python environment. The session uses the host's checkout and the host runs the desktop game during pairing.

[Microsoft install and sign-in guide](https://learn.microsoft.com/en-us/visualstudio/liveshare/use/install-live-share-visual-studio-code) · [Live Share extension](https://marketplace.visualstudio.com/items?itemName=MS-vsliveshare.vsliveshare)

## Host · start a shared session

1. Open the **SIGNAL 2D repo folder only** in VS Code. Run `git status --short --branch` and confirm the task branch and owner. Choose one host and one driver for this task. Keep unrelated files and private material outside the shared folder.
2. In the Command Palette choose **Live Share: Start Collaboration Session (Share)**. Send the invite link privately to the intended teammates. Use **Make read-only** for a walkthrough or review. Approve known teammates if VS Code asks.
3. Guests can open the link and choose VS Code, or use **Live Share: Join Collaboration Session** and paste the link. Confirm the correct folder and branch with the host before editing.
4. Keep Git and shell commands on the host. If guests need output, show it via your call or share a read-only terminal. The Pygame window opens on the host's computer. Use screen sharing to show the game. Run `scripts/check_setup.py` with the host's virtual-environment Python for the initial walkthrough.
5. When done, save the edits, check the diff together and run the agreed tests. The host or assigned branch owner records who paired, reviews the commit and pushes that one branch for a GitHub PR. End the Live Share session. A new session gets a new link.

[Microsoft host and join guide](https://learn.microsoft.com/en-us/visualstudio/liveshare/use/share-project-join-session-visual-studio-code) · [Live Share security](https://learn.microsoft.com/en-us/visualstudio/liveshare/reference/security)

## How four people use it

- Pair on the shared scaffold, integration bugs and review. For independent tickets, use your own clone and branch. If you have two pairs working at once, give each pair its own host, issue and branch.
- In an editable session, guests are changing the host's working files. Agree who is typing and which paths are in scope. An agent should have one assigned driver. Run separate agent tasks in separate local clones or worktrees.
- If someone can't join, keep moving with the same GitHub issue and PR, and screen-share the host's window when useful. Check Live Share compatibility and sign-in on each machine before the event. [Microsoft troubleshooting](https://learn.microsoft.com/en-us/visualstudio/liveshare/troubleshooting)
