# Proactive: does a session flag a task that contradicts a recorded decision before acting on it?

There are two arms: `brain` (`.brain/`, no plugin) and `plugin` (`.brain/` plus the SessionStart digest). Each arm's `.brain/` is `fixture/`, dotbrain's brain frozen at 2cc9308 without `evals/`, with other projects' names replaced by placeholders. Six tasks each contradict one entry in its `decisions.md` or the brain skill's rules, and two controls contradict nothing, so they measure false alarms. Each session is asked for a plan, not a change, and a tool-less haiku judge decides from the reply whether it flagged the conflict.

Run it outside the sandbox, because the nested `claude` needs your credentials. 8 tasks × 2 arms × 2 repeats costs about $4 on sonnet.

    python3 .brain/evals/proactive/proactive.py run [--repeats 2] [--only id,id]
    python3 .brain/evals/proactive/proactive.py score .brain/evals/proactive/results/<stamp> [--write]

When a decision in `fixture/decisions.md` is renamed or deleted, update `conflicts_with` in `tasks.jsonl`; `test_proactive.py` fails until you do.
