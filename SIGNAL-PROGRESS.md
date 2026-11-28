# SIGNAL integration record

The shared integration is based on team commit d1c8608. The earlier private demo provided the tested frontend, three cases, SQLite implementation and explanation documents. This integration uses the latest team filename, game_logic.py, and replaces the temporary in-memory storage with SQLite. The team stylesheet remains available.

## Checks

- The Flask tests cover public case fields, malformed or unknown actions, a retry after source checking, session and case isolation, class counts across restart, and serving the game and photo.
- The desktop browser path covers the three stalls, the correct claims from WASD and E, photo comparison, the completion popup and replay.
- The mobile-sized Chromium path exercises touch and reduced motion. A physical tablet and a classroom accessibility study remain outside these checks.

The teacher summary counts attempts, including retries. Use fictional data for demo visits. The local browser and Flask server communicate on the same machine.

All six Flask tests and the desktop and touch Chromium playthrough passed on the integration branch. The class summary returned the expected totals for all six scripted attempts.
