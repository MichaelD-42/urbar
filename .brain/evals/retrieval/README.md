# Retrieval: can a fresh session answer questions that only .brain/ records?

Three arms: `none` (no `.brain/`), `brain` (`.brain/`, no plugin), `plugin` (`.brain/` plus the SessionStart digest). Each arm runs on a temp copy of the repo whose `.brain/` is `fixture/`: dotbrain's brain frozen at 2cc9308 without `evals/`, with other projects' names replaced by placeholders, so the gold answers never leak and the questions don't drift with this repo's own brain.

Run it outside the sandbox, because the nested `claude` needs your credentials. 13 questions × 3 arms costs about $3.70 on sonnet.

    python3 .brain/evals/retrieval/retrieval.py run [--only id,id] [--model sonnet]
    python3 .brain/evals/retrieval/retrieval.py score .brain/evals/retrieval/results/<stamp> [--write]

A tool-less haiku judge compares each answer with the question's `reference` in `questions.jsonl`, and counts "not recorded, but probably…" as wrong. Re-judging a saved run costs about $0.10.
