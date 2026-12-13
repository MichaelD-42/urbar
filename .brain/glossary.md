# Glossary

<!-- One `## Term` heading per entry, definition below it. Alphabetical. -->
## Brain
The `.brain/` directory in a repo: glossary, backlog, capabilities, decisions, principles, journal, queue, rubrics, evals, plans and specs, helper scripts. Committed with the code.

## Digest
The capped summary of `.brain/` that the SessionStart hook injects: principle headings, open backlog, the last two journal days' headings, recent decisions, rubrics and evals, glossary terms.

## Domain repo
The git repo of one domain or department that kanzlei harvests into: the list of brains it reads, the harvested entries and the conflicts between them.

## dotbrain
The current tool (repo `dotbrain`): a project brain in `.brain/` plus a software factory. It builds vogt, urbar and zunft, then is decommissioned.

## Harvest
kanzlei reading the public files of a listed brain at one commit, and replacing what it holds from that brain with what it read.

## Init
`brain.py init`, the scaffold step of setup: it creates the `.brain/` files and directories that are missing and writes the tracker mapping. It overwrites nothing except a mapping file or block it wrote itself and nobody has edited since.

## kanzlei
Domain- or department-level second brain. It harvests and combines knowledge from many urbar instances. A second skill in the `urbar` plugin.

## Private area
The `.brain/private/` directory of a brain: content that stays in its project, such as customer or people data. kanzlei never reads it.

## Setup
The skill the user starts to prepare a repo for the brain, whether new, adopting or behind the current conventions. It runs init and the steps that need the user's agreement, and running it again changes only what is missing or out of date. dotbrain ships it as `/brain:setup`; urbar has not extracted it yet.

## Tracker mapping
The `docs/agents/` files and the `## Agent skills` block that tell Pocock's skills the repo's issue tracker is `.brain/`: backlog lines and queue files, triage roles as their states, single-context domain docs. Setup writes it from one template in the plugin.

## urbar
Project-level second brain: the documentation and knowledge of one project. Successor to dotbrain's brain.

## vogt
The team-lead tool (repo `vogt`): an agentic framework for running a team as team lead (email, calendar, tickets, projects) with an HTML dashboard, built on the Claude Agent SDK. It orchestrates urbar and zunft and ships no connectors.

## zunft
Software factory: refinement, queue, implement, test, deploy. Successor to dotbrain's factory.
