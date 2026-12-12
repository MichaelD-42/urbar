# Scaffold the urbar plugin, marketplace, pyproject and CI
kind: feature
done when: `uv run --locked pytest -q` and `uvx ruff@0.17.7 format --check` pass locally, and `gh run list --workflow test --branch main --limit 1` shows `success` for the push of this item, run on ubuntu-latest and windows-latest
spec: none

S2 item 1 of `.brain/specs/2026-12-12-urbar-kanzlei-spec.md`. Mirror dotbrain's packaging under the new name: a root `.claude-plugin/marketplace.json` for a marketplace named `urbar` listing one plugin `urbar` at `./plugins/urbar`, and `plugins/urbar/.claude-plugin/plugin.json` at version 0.1.0, author and licence as in dotbrain. A stdlib-only `pyproject.toml` like dotbrain's (Python >= 3.12, uv with `package = false`, dev group pytest only, ruff line length 120, pytest testpaths `plugins/urbar/tests`), with `uv.lock` committed. `.github/workflows/test.yml` like dotbrain's: `uv run --locked pytest -q` on ubuntu-latest and windows-latest, `ruff format --check` on Ubuntu. A `.gitignore` for `__pycache__/`, `.pytest_cache/`, `.venv/`.
Out of scope: skills, `hooks.json`, scripts, cosmic-ray and `mutate.sh` (item 2 brings them with the scripts).
Tests: `plugins/urbar/tests/test_manifest.py` asserts that both JSON files parse, that the marketplace and the plugin are both named `urbar`, that the marketplace entry's `source` resolves to a directory holding `.claude-plugin/plugin.json`, and that the plugin version is `0.1.0`. Read files as UTF-8 explicitly (Windows CI).
Tunable: none
