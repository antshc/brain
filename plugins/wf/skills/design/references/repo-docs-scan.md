# Repo docs scan

Ground a design in the repository's written architecture before code research. An `explore` subagent finds candidate docs; the Architect session loads them once and records them in `<artifact-root>/docs-index.md`. The index is the context ledger: a `loaded` row means the doc is already in this session's context, so never reload it. Docs state intent; code research later confirms or contradicts it.

Modes: **Initial** (Phase A) and **Delta** (see Delta scan).

## Contents

- Find
- Load
- Index
- Using loaded docs
- Delta scan

## Find

Spawn one `explore` subagent, `name` `docs-explorer`; it is read-only and returns candidates inline. Pass the task, touched paths, repository root, out-of-scope folders from repository instructions, the absolute path of this file, and, in Delta mode, the current `docs-index.md` and the user answers. Spawn unavailable → run Find in this session.

1. List tracked Markdown from the repository root: `git ls-files -- '*.md' '*.mdx'`; outside Git, glob `**/*.md`. Exclude folders that repository instructions mark out of scope, vendored or generated trees (`node_modules/`, `vendor/`, `dist/`, `build/`, `.venv/`), `tmp/`, the artifact root, changelogs, release notes and test fixtures. *Done when* the file count and exclusion rules are recorded.
2. Classify each file by the first matching row (case-insensitive):

| Kind | Match | Read |
|---|---|---|
| Architecture | `ARCHITECTURE*.md`, `docs/architecture/**`, arc42 documents | Always, full |
| Glossary | `GLOSSARY*.md`, `CONTEXT*.md`, `docs/glossary*` | Always, full |
| Deployment | `DEPLOY*.md`, `INFRASTRUCTURE*.md`, `OPERATIONS*.md`, `docs/deploy*/**`, `docs/runbooks/**` | Always, full |
| Contributor rules | `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `DEVELOPMENT.md`, `.github/copilot-instructions.md`; `.github/instructions/*.instructions.md` whose `applyTo` matches touched paths | Always, full |
| Root overview | Root `README.md` | Always, full |
| Decision record | `docs/adr/**`, `docs/decisions/**`, `docs/concepts/**` | When relevant |
| Service | `docs/building-blocks/**`, service or component docs | When relevant |
| Feature design | `docs/ongoing/**`, `docs/hld/**`, `docs/design/**`, `docs/plans/**`, specs | When relevant |
| Subsystem doc | `README.md` or `ARCHITECTURE.md` inside a touched or neighboring folder | When relevant |
| Research | `docs/research/**` | When relevant; evidence, not authority |
| Other | Everything else | Triage only |

1. **Relevance.** A doc is relevant when its path, title, headings, or index row mentions a touched subsystem, path, deployable, contract, service, or a glossary term from the task. Triage by path and headings (`grep -n '^#'`), not full reads. When `ARCHITECTURE.md` has ADR, Concept or building-block indexes, select records by their Summary and Trigger rows. *Done when* every inventoried file is marked relevant or not, with a reason for relevant ones.
2. **Return** inline: the exclusion record, then one line per candidate `path | kind | Always or relevant | reason`, then each missing Always kind (no glossary, no deployment doc). Delta mode returns only paths absent from the index. *Done when* every candidate has a reason.

## Load

Architect reads every Always and relevant candidate in full, continuing truncated reads to end of file; skip paths already `loaded` in the index. Missing Always kind → record a gap; never invent its content. *Done when* each candidate is `loaded`, `triaged`, `excluded` or `missing`.

While reading, note only facts that constrain the design, each as a checkable rule with a `path:line` citation (`Domain types import no I/O adapters (ARCHITECTURE.md:42)`):

- **Terms:** glossary terms the design must use; synonyms to avoid.
- **Boundaries:** modules, layers, deployables, state ownership, allowed dependency directions.
- **Decisions:** ADR and Concept rules with status; superseded records are history, not constraints.
- **Services:** each building block's responsibility, contract and owner.
- **Deployment:** deployables, environments, runtime and hosting, configuration and secrets, scaling, rollout ordering; each one that limits where a seam or state may live.
- **Conventions:** structure, naming, error handling, testing and tooling rules from contributor files.
- **Conflicts:** doc vs doc, doc vs task. Record each as an open question in `review-log.md`; never resolve it silently.

## Index

Write `<artifact-root>/docs-index.md`, one row per inventoried candidate; Delta mode appends rows and never rewrites `loaded` rows.

| Path | Kind | Status | Why relevant | Gist |
|---|---|---|---|---|
| `docs/adr/0007-x.md` | Decision record | `loaded` | touches queue ownership | one line: the rule this doc imposes |

`Status`: `loaded` (read in full, in context), `triaged`, `excluded`, `missing`. No Markdown found → write `No repository docs found.` and continue. *Done when* every candidate has a row with a status.

Constraints go to `rationale.md` Docs basis with the Concept, ADR or service doc named by path and title; conflicts and gaps go to `review-log.md` open questions. Reopen a `loaded` doc only to check one cited `path:line`.

## Delta scan

Run when user answers, evidence outcomes or a Scrap change the question set: checkpoint corrections or ask replies, an answered evidence-routing question, regrounding. Re-run Find in Delta mode with the answers, then Load and Index only the returned paths. Answer or evidence names a Concept, ADR, service or subsystem absent from the index → add it. Nothing new → log `no new docs` in `review-log.md`. *Done when* each new doc has an index row and the answer's constraints reach the sketch, `module-map.md` docs basis and rationale Docs basis.
