# Decisions

<!-- Append `## YYYY-MM-DD: choice`, then one paragraph of at most ~80 words: why, then `Lost:`. A decision that replaces another deletes it and says `Replaces: <old heading>`; git history keeps the old one. -->
## 2026-11-28: Ship the strategy as a plugin, not a per-repo AGENTS.md
A template AGENTS.md copied into each repo drifts, and changing the strategy means editing every copy. The plugin holds the convention; each repo holds `.brain/` data, plus the marked tracker mapping that setup writes from a plugin template and refreshes. Lost: zero-install portability to non-Claude tools, recoverable with a one-line AGENTS.md pointer.

## 2026-11-28: Inject context with a SessionStart hook, write via an on-demand skill
Reading must not depend on Claude remembering, so an always-on plugin hook injects the layout and a capped digest. Write procedures matter only when writing, so they live in the skill. Lost: a hook that makes the session itself journal; the Stop hook's background writer journals without it.

## 2026-11-28: Keep the digest, but judge it on proactive use, not Q&A
On direct questions, sessions with and without the digest both scored 10/10, because Grep finds `.brain/` unaided; the digest only saved tool calls. Its real job is surfacing a decision nobody asked about. Lost: nothing yet; drop the hook if a proactive eval in a repo whose tasks don't name `.brain/` shows no difference.

## 2026-11-28: Project rubrics and evals live in .brain/, eval answer keys are hidden from the sessions under test
Rubrics and evals are the project's quality bar, built from feedback, so they belong with its durable knowledge and the digest lists them. Rubrics are meant to be read; gold answers are not, so eval runners stage a copy without `.brain/evals/`. Lost: a plain root `eval/` dir with nothing to exclude.

## 2026-11-28: Run distill.py from the SessionStart hook on a weekly stamp, not a system timer
Only repos in active use get distilled, nothing is installed on the machine, and a repo reopened after weeks loses no prompts because each run covers everything since the last stamp. Lost: distilling repos nobody opens, which have nothing new anyway.

## 2026-11-28: Check the brain's consistency inside the weekly distill run
Distill already sends the brain to the model weekly, so it also proposes `conflict` fixes: contradicting or obsolete decisions, done or obsolete backlog items, terms defined twice, rubrics against decisions, over-long decisions. Same trigger, same review. Lost: a deterministic linter, deferred until a malformed entry shows up.

## 2026-11-28: Delete replaced decisions instead of marking them superseded
Superseded entries still filled the digest's last five and cluttered search, and git history keeps every deleted entry. The new decision names the old heading with `Replaces:`. Lost: seeing the history without `git log -p`.

## 2026-11-28: A decision is a heading and one paragraph of at most ~80 words
The heading states the choice; the body gives why and `Lost:`. How it was built stays out, because code and git hold that. Entries had crept to 110 words of implementation detail, which the digest and every search pay for. A decision needing more is usually two. Lost: room for nuance, which belongs in the journal or a spec.

## 2026-11-28: Delete done backlog items; list shipped capabilities in capabilities.md
Ticked lines piled up in the backlog and the distill prompt, and git history already keeps them. What the project can do now is worth one read, so `capabilities.md` holds a dated line per shipped capability, newest first, like a changelog. Lost: the done list in the backlog itself, and a second file the skill has to remember to write.

## 2026-12-05: The user's personal rule files stay out of the plugin
They encode one person's style and name other private projects, and Claude Code already loads `~/.claude/rules/`, so a plugin copy would cost context twice and drift. They live in a private settings repo. Only generic safe-shipping rules, such as committing by path and never skipping hooks, go into the factory skill. Lost: the user's full setup on other people's machines.

## 2026-12-12: Pocock's skills replace superpowers in refine and the factory
superpowers is disabled on the user's machine, so its references in refine, the factory builder and the session guide only reached their fallbacks. Refine sends UI questions to `prototype`, builders plan inline, and the guide still sends plans and specs to `.brain/plans/` and `.brain/specs/` by instruction, as before. Lost: superpowers' Visual Companion and written plans; re-enabling it brings them back.

## 2026-12-12: Setup writes the tracker mapping as marked files from a plugin template, not through the SessionStart hook
Codex reads files but never our hooks, and Pocock's own setup looks for the `## Agent skills` block, so injecting the mapping would leave both blind. A hash marker lets a rerun refresh unedited copies and leave edited ones for the user, which ends the drift between repos. Lost: a repo without copies of the convention, which the 2026-11-28 plugin decision preferred.

## 2026-12-12: Mutation-test the scripts with cosmic-ray, not mutmut
mutmut 3 switches a mutant on only when the function's module name matches the file path, but the tests import `distill` from `sys.path` and run `brain.py` and `factory_runs.py` as `__main__`, so mutmut stops before running any mutant. cosmic-ray mutates the file on disk and runs the suite as a command, so subprocesses see the mutant. Not in CI: a full run takes about an hour. Lost: mutmut's speed and its in-process trampolines.

## 2026-12-12: Setup's first distill runs once per repo, guarded by its own marker rather than the hook's stamp

The SessionStart hook stamps a 7-day run in any repo whose `.brain/` exists when the session opens, so a setup run guarded by that stamp would never read days 8 to 30 in the repos setup is for. Setup's run reads from 30 days back through `maybe_distill` and is skipped only when `.brain/.distill-setup` exists. Lost: proposals for days 1 to 7 can appear twice when both runs start on the same day.

## 2026-12-12: Markdown files are the source of truth; any graph is derived
A graph such as Neo4j is built from the markdown and can be rebuilt from it at any time. Lost: no fact may live only in the graph, and every graph query needs a current rebuild.

## 2026-12-12: dotbrain builds its successors, then is decommissioned
dotbrain (brain and factory) plans and builds vogt, urbar/kanzlei and zunft; its factory moves into zunft and its project brain into urbar. It is scaffolding, not a product: it gets no new features beyond what building the successors needs. Lost: improvements to dotbrain that the successors don't need.

## 2026-12-12: urbar stays Python, extracted from dotbrain
The three repos split by language: vogt is TypeScript for the fuller Agent SDK hook set, while urbar keeps dotbrain's stdlib Python so moving it is a split, not a rewrite. The full reasoning is in the vogt repo, `.brain/specs/2026-12-12-stack-findings.md`. Lost: one toolchain across the three repos.

## 2026-12-12: dotbrain's factory finishes the setup skill (009); urbar extracts it later
dotbrain keeps building queue item 009 instead of urbar building setup fresh; urbar takes it over with the rest of `brain.py` at extraction. This departs from the vogt inventory's advice (W02, finding 4) and is an exception to the rule that dotbrain gets no new features. Lost: building setup once, against urbar's own layout; any change urbar makes to init before extraction must also reach the ported setup.

## 2026-12-12: urbar takes over dotbrain's brain as the vogt inventory (W02) assigns it
urbar takes `brain.py` except `doctor` and the digest's queue section, `distill.py`, the principles seed, the templates, the hooks, the brain skill without its factory lines, the four evals and the urbar half of the decisions and glossary; zunft takes refine, the factory and `doctor`. The inventory already maps every file, so it is not redone; its table is rechecked against dotbrain's head at extraction. Lost: nothing yet.

## 2026-12-12: The plugin is named urbar; the `.brain/` directory keeps its name
Five repos hold a `.brain/` today, so renaming the directory would need a migration, while the plugin name is code that changes one reference in zunft's contract (`brain:brain` becomes `urbar:brain`). Lost: one name for the tool and its directory.

## 2026-12-12: Private content lives in `.brain/private/`, and kanzlei reads only an allowlist of other files
vogt's W10 asks for a boundary kanzlei cannot cross by construction. A reader that opens only listed public files never sees `.brain/private/`, while a per-line marker relies on one function remembering to strip it. Defined here under vogt's rule that the first repo to need the marker defines it; vogt's brain must record it and drop its line-marking decision. Lost: mixing private and public lines in one file.

## 2026-12-12: kanzlei pulls brains it is told about; urbar knows nothing of kanzlei
kanzlei reads each brain through git at a recorded commit, from a list of repos kept in kanzlei's own repo. Push would make every project depend on kanzlei, and scanning a directory would harvest brains nobody named, such as a customer project. Lost: harvesting a new brain without adding it to the list.

## 2026-12-12: kanzlei harvests only glossary, decisions, principles and capabilities
These four hold a project's durable knowledge, and they are the allowlist the private-area decision relies on. Journal, backlog, queue, plans, specs, proposals, evals and `private/` are work state or raw history of one project. Lost: cross-project views of open work and journals.

## 2026-12-12: A harvested entry ends with `(<repo>:<file>@<commit> YYYY-MM-DD)`
This reuses the shape of vogt's provenance marker, so one parser reads both. Every entry names the repo, file and commit it came from. Lost: nothing yet.

## 2026-12-12: kanzlei reports conflicts and never merges them; a re-harvest replaces a brain's entries wholesale
When two brains define a term or decide a question differently, kanzlei keeps both with their provenance and flags the conflict for a person, because surfacing disagreements is what it is for. Replacing everything from a brain on each harvest keeps it idempotent and drops entries deleted at the source. Lost: an automatic winner, such as the newest commit.

## 2026-12-12: kanzlei writes its harvest as markdown into a domain repo
Each domain or department has its own git repo holding the list of brains, each brain's four harvested files with provenance under `brains/<name>/`, and `conflicts.md` across them, all committed so history shows how the domain drifted. Per-brain directories make a re-harvest replace one directory. It stays plain markdown, so search and the digest work on it unchanged. Lost: a cache outside git and a graph database as the store.

## 2026-12-12: urbar ships one plugin with two skills, brain and kanzlei
kanzlei needs urbar's brain parser, and separately installed plugins cannot import each other's code, so both packages ship in the `urbar` plugin. Two plugins would copy the parser, and a pip package would break the no-install model. Lost: installing kanzlei without urbar, and a skill that sits unused in project repos.

## 2026-12-12: A harvest runs only when a person or vogt starts it
`kanzlei harvest` runs in the domain repo on request. A timer contradicts vogt's stance of no background service, and a weekly run from the SessionStart hook, as distill has, can be added cheaply once harvests are routine. Lost: a domain repo that stays current on its own.

## 2026-12-12: No derived graph until a question needs one (vogt's W12)
Search over markdown answers lookups, and conflicts come from comparing headings, so nothing designed so far needs a graph. A graph is built, derived and rebuildable from markdown, only for a concrete question that markdown and search cannot answer, and that question is recorded with it. Lost: graph queries across brains for now.

## 2026-12-12: An async Stop hook starts a silent background journal writer instead of nudging the session
The nudge continued the turn and filled the chat. A Stop hook marked `async: true` instead spawns, when commits are newer than the journal and no writer runs, a detached headless Haiku that writes an entry if one is due and commits only that file. Stop catches every commit, unlike PostToolUse; SessionEnd may never fire in loops. Replaces: "Journal on a Stop-hook nudge per batch of new commits, not at session end". Lost: entries written with the live session's full understanding.

## 2026-12-12: urbar ships as an MVP first; kanzlei starts once urbar works
The project brain is built alone first (queues 001 to 005), and kanzlei starts only when urbar runs in place of dotbrain's brain. The harvest decisions and the S2 spec stay as the plan for kanzlei. Lost: an early check of the harvest contract against real use, beyond W11's prototype.

## 2026-12-13: The silent journal writer commits with `git commit -- <path>`
Replaces: "The silent journal writer commits through a private index (GIT_INDEX_FILE), not `git commit -- <path>`, so another session's uncommitted journal text stays out of its commit". Two fix rounds on the private index still left concurrency holes in its undo and index wait; the pathspec commit has none of that machinery. Lost: keeping another session's uncommitted text in the same day file out of the writer's commit.

## 2026-12-13: A failed journal commit stays pending and the next writer run commits it; nothing is undone
Every undo of the index lost to the same index.lock race it was meant to clean up, three fix rounds in a row. A pending entry staged on disk is a consistent state, and a writer that first commits pending journal files, then journals the commits that started its run with the pending text in Haiku's prompt, closes the crash duplicate too. Lost: a clean index after a failed run.

## 2026-12-13: Distill flags proposals that touch private content for review instead of retargeting them
Three fix rounds showed that matching text cannot keep a paraphrased private line out of `decisions.md` or `glossary.md`. Every proposal is already a draft a person reviews, so a flag on every proposal outside `private/` from a run that read private entries puts the check where someone reads it anyway. Replaces the retarget in `keep_private()` on factory/005-private-area. Lost: automatic routing of private text into `private/`; a reviewer who ignores the flag can still copy it public.
