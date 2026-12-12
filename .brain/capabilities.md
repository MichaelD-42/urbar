# Capabilities

<!-- What the project can do now, like a changelog: `- YYYY-MM-DD: capability`, newest at the top. Add a line when work ships, typically the backlog item it closes. -->
- 2026-12-12: the distill, proactive, retrieval and trigger evals run from `.brain/evals/` against `plugins/urbar`, and their unit tests run in the pytest suite; retrieval and proactive stage a frozen fixture brain (dotbrain's `.brain/` at 2cc9308) instead of this repo's own
- 2026-12-12: the `urbar` plugin carries the project brain moved from dotbrain at 2cc9308: the `brain` skill, `brain.py` (`init`, `context`, `nudge`; no `doctor`, no queue section in the digest), `distill.py`, the principles seed, the tracker templates, the SessionStart and Stop hooks, and `.brain/scripts/mutate.sh` for cosmic-ray
- 2026-12-12: urbar installs as a Claude Code marketplace `urbar` with one plugin `urbar` (0.1.0, no skills yet); a uv-locked pytest suite runs in CI on Ubuntu and Windows, with a ruff format check on Ubuntu
