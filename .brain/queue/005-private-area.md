# Private area: init creates .brain/private/, the digest and distill read it
kind: feature
done when: `uv run --locked pytest -q` and `uvx ruff@0.17.7 format --check` pass with the tests below; `gh run list --workflow test --branch main --limit 1` shows `success` on ubuntu-latest and windows-latest
spec: .brain/specs/2026-12-12-urbar-kanzlei-spec.md

S2 item 3, after queue 002. Decision "Private content lives in `.brain/private/`, and kanzlei reads only an allowlist of other files" (2026-12-12). `private/` mirrors the four kinds vogt writes, in the public formats: `private/decisions.md`, `private/glossary.md`, `private/backlog.md`, `private/journal/YYYY-MM-DD.md`. `init` creates only `private/` with a `.gitkeep`; the first writer of a private entry creates its file.
The digest gains one section, `Private (.brain/private/)`, shown only when private entries exist: private decision headings, glossary terms, open backlog lines and the last two days' journal headings, each prefixed with its kind (`decision:`, `term:`, `backlog:`, `journal <date>:`), each kind capped like its public section. Public sections stay as they are.
distill's `existing()` also reads the four private kinds (the last two private journal days), so conflicts between private and public entries are proposed.
The brain skill's "what goes where" table gains a `private/` row: write there when an entry carries customer or people data; same formats as the public files; kanzlei never reads it.
Tests: test_brain.py: `init` creates `.brain/private/.gitkeep` and a second `init` changes nothing; the digest shows the private section with kind prefixes when private entries exist and has no such section otherwise. test_distill.py: `existing()` includes text from `private/decisions.md` and `private/glossary.md`.
Tunable: none
