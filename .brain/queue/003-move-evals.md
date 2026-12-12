# Move dotbrain's four evals into urbar, with retrieval and proactive on a frozen fixture brain
kind: feature
done when: `uv run --locked pytest -q` passes with the four evals' tests in pytest's testpaths; `rg -n "plugins/brain" .brain/evals` finds nothing while `rg -n "plugins/urbar" .brain/evals` finds hits; `gh run list --workflow test --branch main --limit 1` shows `success` on ubuntu-latest and windows-latest
spec: .brain/specs/2026-12-12-urbar-kanzlei-spec.md

S2 item 2b, after queue 002. Copy `.brain/evals/{distill,proactive,retrieval,trigger}/` from dotbrain at commit 2cc9308 (github.com/MichaelD-42/dotbrain): READMEs, runners, case files and tests, not `results/` (past results stay in dotbrain). Rewrite every `plugins/brain` path to `plugins/urbar`, and add the four directories to pytest's testpaths.
distill and trigger carry their own fixture brains and need nothing more. retrieval and proactive measured the live repo's brain, which in urbar differs from dotbrain's: give each a frozen fixture, dotbrain's `.brain/` at 2cc9308 without `evals/`, stored inside the eval's directory, and make the runner stage that fixture instead of the live `.brain/`. retrieval still stages this repo's code with it; its questions whose gold is a code path point at `plugins/urbar/...`. proactive's test that each dated `conflicts_with` names a recorded decision reads the fixture's `decisions.md`.
No eval is run against a model in this item; runs stay manual (about $4 each).
Tests: the evals' own test files, adapted only for paths and the fixture; no test is removed or loosened.
Tunable: none
