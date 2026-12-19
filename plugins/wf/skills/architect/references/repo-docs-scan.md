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

1. List tracked Markdown from the repository root: `git ls-files -- '*.md' '*.mdx'`; outside Git, glob `**/*.md`. Exclude folders that repository instructions mark out of scope, vendored or generated trees (`node_modules/`, `vendor/`, `dist/`, `build/`, `.venv/`), `tmp/`, the artifact root, changelogs, release notes and test fixtures. **Done when:** file count and exclusion rules are recorded.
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

1. Mark relevance by touched subsystem, path, deployable, contract, service, or glossary term. Triage by path and headings (`grep -n '^#'`), not full reads. Select indexed ADR, Concept or building-block records by Summary and Trigger rows.
2. Return the exclusion record, one line per candidate `path | kind | Always or relevant | reason`, and each missing Always kind.

**Done when:** every candidate has a reason.

## Load

Architect reads every Always and relevant candidate in full; skip paths already `loaded` in the index. Missing Always kind → record a gap; never invent it.

Note checkable constraints with `path:line`: terms, boundaries, decisions, services, deployment, conventions and conflicts. Conflicts go to `review-log.md`; never resolve silently.

**Done when:** each candidate is `loaded`, `triaged`, `excluded` or `missing`.

## Index

Write `<artifact-root>/docs-index.md`, one row per inventoried candidate; Delta mode appends rows and never rewrites `loaded` rows.

| Path | Kind | Status | Why relevant | Gist |
|---|---|---|---|---|
| `docs/adr/0007-x.md` | Decision record | `loaded` | touches queue ownership | one-line imposed rule |

Status is `loaded`, `triaged`, `excluded` or `missing`. No Markdown → write `No repository docs found.` and continue.

Constraints go to the rationale's Docs basis with used Concept, ADR or service path/title; conflicts/gaps go to `review-log.md`. Reopen a loaded doc only for one cited `path:line`.

**Done when:** every candidate has a status.

## Delta scan

Run when user answers, evidence outcomes or Scrap change the question set. Re-run Find with answers and the index, then Load and Index only returned paths. Answer/evidence names a missing Concept, ADR, service or subsystem → add it. Nothing new → log `no new docs`.

**Done when:** each new doc is indexed and its constraints reach sketch, module map and rationale.
