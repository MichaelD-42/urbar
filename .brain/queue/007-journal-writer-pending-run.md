# Journal writer: a run that commits pending journal files still journals its commits
kind: defect
done when: `uv run --locked pytest -q` and `uvx ruff@0.17.7 format --check` pass with the tests below; `gh run list --workflow test --branch main --limit 1` shows `success` on ubuntu-latest and windows-latest
spec: none

`write_journal` in plugins/urbar/skills/brain/scripts/brain.py commits pending journal files and returns, so the work commits that started the run are never journaled: the next hook check and log range both start after the pending commit. Trigger: leave an uncommitted day file in `.brain/journal/`, make a work commit, run the writer.
Ruling (2026-12-13, decision "A failed journal commit stays pending and the next writer run commits it; nothing is undone"): read the log range (`last`, `since`) and the pending files' text before committing them, commit them, then ask Haiku for an entry on that range as now. The prompt gains an `<already in the journal>` block holding the pending text, and the instruction to reply NONE when it already covers the commits, so a failed or crashed run's entry is not written twice. With no pending files the block is absent.
Also from review of item 004: the pending check and the `git add` cover all of `.brain/journal`, so untracked non-.md files there (editor swap files, .DS_Store) are committed as journal. Both use `.brain/journal/*.md`.
Tests: test_brain.py, through the existing fake-`claude` writer harness: with a pending day file and a newer work commit, the writer commits the pending file and then a new entry for the work commit (two journal commits); the prompt the stub received contains the pending text; when the stub answers NONE, only the pending commit lands; an untracked `.brain/journal/x.swp` beside a pending `.md` stays untracked.
Tunable: none
