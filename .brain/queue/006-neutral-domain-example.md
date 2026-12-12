# Replace the dotbrain-only decision quoted in the domain.md template with a placeholder
kind: defect
done when: `uv run --locked pytest -q` and `uvx ruff@0.17.7 format --check` pass with the test below; `gh run list --workflow test --branch main --limit 1` shows `success` on ubuntu-latest and windows-latest; running `python3 plugins/urbar/skills/brain/scripts/brain.py init` in this repo rewrites `docs/agents/domain.md` to the new text with a new `brain:setup` marker
spec: none

After queue 002. The template `plugins/urbar/skills/brain/templates/docs/agents/domain.md` ends its "Flag decision conflicts" section with a quote of dotbrain's decision "2026-12-05: The factory ships to trunk after its own review, with no pull requests", which exists only in dotbrain and zunft, so every repo init maps carries it. Trigger: run `init` in any repo and read the last line of `docs/agents/domain.md`. Replace the example with `> _Contradicts "YYYY-MM-DD: <the decision's heading>", but worth reopening because…_`. Change nothing else in the template. init's hash marker then refreshes every unedited copy on its next run; commit this repo's refreshed `docs/agents/domain.md` with the change.
Tests: test_brain.py: no `docs/agents/*.md` template in the plugin contains a quoted dated decision heading (regex `"\d{4}-\d{2}-\d{2}: `), with a control assertion that the same regex matches the old example text.
Tunable: none
