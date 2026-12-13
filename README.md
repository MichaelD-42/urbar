# urbar

urbar is a Claude Code plugin that gives a repository a durable memory in `.brain/`. It holds what a fresh session needs and cannot read from the code or git history: the project's terms, decisions, open work, shipped capabilities, engineering principles, a dated journal, and its quality bar as rubrics and evals. Everything is plain markdown committed with the code, so search, review and history work on it unchanged.

Status: 0.1.0, an MVP. The brain itself works. A private area for content that must stay in its project is still in progress, the setup skill has not yet been ported in, and kanzlei, which combines many brains into one domain view, is planned and unbuilt.

## Install

In Claude Code:

```
/plugin marketplace add MichaelD-42/urbar
/plugin install urbar@urbar
```

Then ask Claude to set up the brain, or run the scaffold yourself from the repo root:

```
python3 ~/.claude/plugins/cache/urbar/urbar/<version>/skills/brain/scripts/brain.py init
```

`init` creates whatever `.brain/` files and directories are missing and writes the tracker mapping (`docs/agents/` and an `## Agent skills` block in `CLAUDE.md`, or `AGENTS.md` if only that exists) that points Matt Pocock's skills at `.brain/` as the issue tracker. It refreshes mapping copies it wrote that nobody edited since, and overwrites nothing else.

The hooks need Python 3.12 or later on `PATH`, and the journal writer and distill need the `claude` CLI. Each hook runs in bash (Git Bash on Windows) and tries `python3`, `python` and `py` in turn, running the first that is 3.12 or later; if none is, it prints one line saying so to stderr and does nothing. Windows without Git Bash is not supported.

## What it does

When a session starts, a SessionStart hook injects a capped digest of `.brain/`: principle headings, open backlog, the last two journal days, recent decisions, rubrics and evals, and glossary terms. A session sees the recorded decisions without being asked to look, which is what lets it flag a task that contradicts one.

The `urbar:brain` skill holds the rules for writing: what goes in which file, in what format, and when. Sessions load it before they write to `.brain/`.

After each turn, an async Stop hook checks whether commits are newer than the journal. If so, it starts a detached writer that asks Haiku for one journal entry on those commits and commits only the day file. It prints nothing into the chat.

Once a week, the SessionStart hook starts `distill.py` in the background. It reads the past week's session transcripts for corrections, preferences and quality bars, checks the brain for contradictions (conflicting or over-long decisions, done backlog items, terms defined twice) and drafts proposals into `.brain/proposals/`. It never edits the brain; a person reviews each proposal.

## The `.brain/` layout

| Path | Holds |
|------|-------|
| `glossary.md` | Project terms a newcomer would misread |
| `decisions.md` | Choices worth not relitigating: why, and what was lost |
| `backlog.md` | Open work, newest first; done items are deleted |
| `capabilities.md` | What the project can do now, as dated changelog lines |
| `principles.md` | The engineering standard, seeded by `init` |
| `journal/YYYY-MM-DD.md` | What happened, what was learned, what is next |
| `rubrics/`, `evals/` | Quality bars checkable by reading, and rerunnable checks with hidden answer keys |
| `plans/`, `specs/`, `queue/`, `scripts/` | Plans, specs, refined work items for a build loop, repo helpers |

Machine-local state (distill stamps, the journal writer's lock and log, proposals) is ignored by `.brain/.gitignore`.

## Development

The plugin's runtime is the Python standard library only. Tests and tooling run through uv:

```
uv run --locked pytest -q
uvx ruff@0.17.7 format --check
```

CI runs both on Ubuntu and Windows. The repository uses SHA-256 object IDs, so tooling that runs a plain `git init` before fetching needs to pass `--object-format=sha256`.

`.brain/scripts/mutate.sh` mutation-tests the plugin scripts with cosmic-ray in a throwaway copy, by default only the lines changed since `origin/main`; a full run takes about an hour, so it stays out of CI.

The four evals in `.brain/evals/` (distill, proactive, retrieval, trigger) measure the plugin's effect on real sessions. They call the model, cost a few dollars per run, and run outside the sandbox; each README gives the command and cost. Retrieval and proactive run against a frozen fixture brain, so their results do not drift with this repo's own `.brain/`.

## License

MIT
