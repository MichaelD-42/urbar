# Eight small defects: Windows hook Python, stale distill stamp, writer test helpers, retrieval keys
kind: defect
done when: `uv run --locked pytest -q` and `uvx ruff@0.17.7 format --check` pass with the tests below; `gh run list --workflow test --branch main --limit 1` shows `success` on ubuntu-latest and windows-latest
spec: none

One item for eight backlog defects, each with its trigger:
1. plugins/urbar/hooks/hooks.json runs `python3`, which on Windows is often missing or the Microsoft Store stub, so both hooks do nothing. Claude Code runs a shell-form hook in Git Bash on Windows, else PowerShell, and `"shell": "bash"` picks bash (code.claude.com/docs/en/hooks, "Command hook fields"). Both hooks set `"shell": "bash"` and try `python3`, `python`, `py` in turn, exec'ing the first that passes a `sys.version_info >= (3, 12)` check with the same script and argument as now. If none passes, the hook prints one line naming the missing Python 3.12+ to stderr and exits 0. Windows without Git Bash stays unsupported. README.md's prerequisite paragraph drops "this is a known defect" and states the probe.
2. `maybe_distill` in brain.py reads `.distill-stamp`; a failed hand run of `distill.py --since 2026-12-01` writes that bare date there, and `now - last` raises TypeError at every session start. A naive stamp time is read as UTC, as distill.py's own `--since` parsing does.
3. `brain.alive` uses `os.kill(pid, 0)`, which succeeds on an unreaped zombie, so `lock_held` and the tests' `wait_for_writer` take a dead writer for a live one. On Linux a process whose `/proc/<pid>/stat` state is `Z` counts as dead.
4. `git_commit`'s CalledProcessError omits git's stderr, so `.journal-writer.log` shows only "exit status 128". The raised error carries git's stderr.
5. test_brain.py `wait_for_writer` only finishes when the writer reaches the fake `reply()` stub, which writes `writer.pid`; otherwise it fails after 30 s as "writer never finished". Its docstring states that precondition and its failure message says writer.pid was never written when that is the case.
6. test_brain.py's pid test launches the writer with its own copy of `writer()`'s env, cwd and exit check; `writer()` takes the argv prefix instead and the test uses it.
7. .brain/evals/retrieval/questions.jsonl `token-threshold`: the reference ("about 1.5k tokens") is recorded nowhere in the frozen fixture. Delete the question; .brain/evals/retrieval/README.md says 12 questions and scales its cost line to match.
8. .brain/evals/retrieval/questions.jsonl `init-overwrite`: the reference says init leaves existing files unchanged, but init adds missing lines to an existing `.gitignore` and refreshes tracker-mapping files it wrote that nobody edited since. The reference says so.
Not in scope: PowerShell hooks, other evals' questions, the fixture itself.
Tests: test_brain.py: each hooks.json command, run through bash with a PATH whose only Python is named `python`, runs its script (SessionStart prints the digest), on both CI runners; with no Python on PATH it exits 0 and prints the stderr line; `context` with a bare-date `.distill-stamp` older than a week exits 0 and starts distill; on Linux a child that exited unreaped counts as not alive; a failed journal commit puts git's stderr in `.journal-writer.log`. test_retrieval.py: the existing question tests pass with 12 questions.
Tunable: none
