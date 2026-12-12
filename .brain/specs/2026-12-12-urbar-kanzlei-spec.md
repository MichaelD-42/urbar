# S2: urbar and kanzlei

Agreed with Michael in a grilling session on 2026-12-12. Each choice below is a decision of that date in `.brain/decisions.md`; this spec says what to build. It is S2 of vogt's wayfinder map and is done when it splits into queue items that meet refine's bar.

## Shape

One repo, one Claude Code plugin named `urbar`, stdlib Python, no install step. The plugin holds two packages and two skills:

- **urbar** (`urbar:brain`): the project brain extracted from dotbrain's `brain` plugin. It runs in every project repo.
- **kanzlei** (`urbar:kanzlei`): the harvester. It runs only in a domain repo and imports urbar's brain reader from inside the plugin.

urbar has no kanzlei code and does not know kanzlei exists.

## urbar: extraction from dotbrain

Source: the W02 inventory, vogt `.brain/specs/2026-12-12-dotbrain-inventory.md`. Recheck its table against dotbrain's head when extracting, because dotbrain's factory is still building setup (009).

Moves unchanged except for the changes listed:

| From dotbrain | Change in urbar |
|---|---|
| `brain.py` `init`, `context`, `nudge`, tracker mapping, banner | Drop `doctor` (goes to zunft). Drop the digest's queue section; see open point 1. `init` also creates `.brain/private/` |
| `distill.py`, `principles.md` seed, `templates/`, `hooks.json` | `domain.md` template gets a neutral example (backlog) |
| `skills/brain/SKILL.md` | Drop the queue and factory lines; add `private/` to the "what goes where" table |
| setup skill (009) and its spec, once dotbrain ships it | Phase 5 calls `doctor`, which leaves for zunft; see open point 2 |
| `test_brain.py` (all but `DoctorTest` and the queue test), `test_distill.py`, the urbar half of `test_skills.py` | Assert the `urbar` plugin's skill set |
| the four evals (distill, proactive, retrieval, trigger), `mutate.sh`, CI on Ubuntu and Windows | none |

The plugin and marketplace are named `urbar`; the skill is `urbar:brain`. The on-disk `.brain/` layout stays as it is, so the five existing brains (agentic-game-factory, dotbrain, ha-workspace, klappe, vogt) work without migration.

### Private area

`.brain/private/` holds a project's content that must not leave it, such as customer or people data, in any of the brain's file formats. It is committed with the repo like the rest of `.brain/`; the boundary it draws is against kanzlei, not against the project's own remote. It mirrors the four kinds vogt writes (decisions, glossary, backlog, journal). The digest lists its entries in a section of their own and distill reads them for conflicts, because both stay inside the project (queue 005).

## kanzlei: the harvest

### Domain repo

A git repo per domain or department, plain markdown:

```
brains.txt                  # one brain per line: <name> <local path or git URL>
brains/<name>/glossary.md   # harvested entries of one brain
brains/<name>/decisions.md
brains/<name>/principles.md
brains/<name>/capabilities.md
conflicts.md                # computed across all brains
.kanzlei/                   # git-ignored: clones of URL brains
```

Entries are kept per brain, not merged into four shared files, so that replacing one brain's entries is replacing one directory.

### `kanzlei harvest [<name>...]`

Started by a person or by vogt, in the domain repo; with no names it harvests every listed brain. Per brain:

1. Resolve the commit: for a local path, its `HEAD`; for a URL, fetch into `.kanzlei/<name>/` and take the default branch's head.
2. Read only `.brain/glossary.md`, `.brain/decisions.md`, `.brain/principles.md` and `.brain/capabilities.md`, each with `git show <commit>:<path>`. No other path is ever read. A missing file yields no entries.
3. Split each file into `## ` entries with urbar's reader, and end each entry with `(<name>:<file>@<short commit> YYYY-MM-DD)`, the date being the commit date.
4. Replace `brains/<name>/` wholesale with the result. Running it twice on the same commit changes nothing.

Then rebuild `conflicts.md` from every `brains/*/` and commit the changed paths by path, with a message naming the brains and commits. No push.

A name in `brains.txt` that cannot be read is reported and its directory left as it was; the other brains still harvest.

### Found while refining item 4 (2026-12-12, deferred with kanzlei)

- `capabilities.md` entries are `- ` lines, not `## ` sections; W11's prototype harvested none of them. The reader needs a line mode, with provenance at the end of the line.
- urbar has no entry reader yet (`brain.py` has only `headings()`); kanzlei should import one from urbar rather than copy it.
- A URL brain cloned with `--filter=blob:none --no-checkout` downloads only the blobs `git show` asks for, so a remote brain's `private/` never reaches the domain repo's machine.
- The domain repo needs `.kanzlei/` ignored and `brains.txt` names validated (they become directory names) before any write.

### Conflicts

A conflict is one `## ` heading in the same kind of file in two or more brains whose bodies differ, provenance aside. `conflicts.md` lists each one with every version and the provenance of every brain that holds that version (W11's prototype kept only the first brain per version, which hid that dotbrain and zunft agree against urbar), for a person to settle in the source brains. kanzlei never picks a winner or edits a brain. Conflicts in meaning under different headings are out of scope here; a distill-style model check can find them later.

## Tests that pin the contract

- **Private canary:** a brain with a unique string in `.brain/private/notes.md`, and the same string in its journal, is harvested; the string appears nowhere in the domain repo. This closes vogt's W10.
- Provenance on every harvested entry, naming the commit harvested.
- Idempotence: two harvests on one commit leave the domain repo byte-identical.
- Deletion: an entry removed at the source disappears on the next harvest.
- Conflict: two brains defining one term differently give one `conflicts.md` entry with both versions; the same text in both gives none.
- W11's acceptance run: harvest the brains on this machine and check the above against real data.

## Work items, in order

1. Scaffold the `urbar` plugin, marketplace, `pyproject.toml` and CI in this repo.
2. Extract urbar from dotbrain per the table, without setup; tests green on Ubuntu and Windows.
3. Private area: `init` creates `.brain/private/`; the skill documents it.
4. kanzlei reader and `harvest` with the tests above.
5. `conflicts.md`.
6. W11 acceptance run on this machine's brains.
7. Extract setup once dotbrain ships 009.

## Open points

1. **The queue section of the digest.** zunft fills it (W02 finding 2), but how urbar offers that extension point is C1's question, not settled here.
2. **Setup's prerequisites phase** calls `doctor`, which moves to zunft. Either setup drops phase 5 or calls zunft's `doctor` when zunft is installed; decide when 009 is extracted.
3. **vogt's brain** still describes a per-line private marker (backlog item).
