# Repo docs scan

Ground a design in the repository's written architecture before code research. Architect's `docs-scanner` subagent runs this procedure; Architect reads only its output. Output: absolute `<artifact-root>/grounding-docs.md`, the sole file written. Docs state intent; code research later confirms or contradicts it.

## Inventory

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
| Feature design | `docs/ongoing/**`, `docs/hld/**`, `docs/design/**`, `docs/plans/**`, specs | When relevant |
| Subsystem doc | `README.md` or `ARCHITECTURE.md` inside a touched or neighboring folder | When relevant |
| Research | `docs/research/**` | When relevant; evidence, not authority |
| Other | Everything else | Triage only |

1. **Relevance.** A doc is relevant when its path, title, headings, or index row mentions a touched subsystem, path, deployable, contract, or a glossary term from the task. Triage by path and headings (`grep -n '^#'`), not full reads. When `ARCHITECTURE.md` has ADR or Concept indexes, select records by their Summary and Trigger rows; open every selected record. *Done when* every inventoried file is marked relevant or not, with a reason for relevant ones.
2. **Read.** Read every Always file and every relevant file in full; continue truncated reads to end of file. Missing Always kind (no glossary, no deployment doc) → record a gap; never invent its content. *Done when* each file is `read`, `triaged`, `excluded` or `missing`.

## Extract

From each read file, keep only facts that constrain the design, each cited `path:line`:

- **Terms:** glossary terms the design names must use; synonyms to avoid.
- **Boundaries:** modules, layers, deployables, state ownership, allowed dependency directions.
- **Decisions:** ADR and Concept rules with status; superseded records are history, not constraints.
- **Deployment:** deployables, environments, runtime and hosting, configuration and secrets, scaling, rollout ordering; each one that limits where a seam or state may live.
- **Conventions:** structure, naming, error handling, testing and tooling rules from contributor files.
- **Conflicts:** doc vs doc, doc vs task. Record each as an open question; never resolve it silently.

Phrase each constraint as a checkable rule (`Domain types import no I/O adapters (ARCHITECTURE.md:42)`), not a summary.

## Output

Write `grounding-docs.md` with these sections:

- `## Sources`: table `Path | Kind | Status | Relevance`.
- `## Constraints`: subsections Terms, Boundaries, Decisions, Deployment, Conventions; one cited rule per bullet.
- `## Conflicts and gaps`: conflicts, missing kinds, unreadable files.

No Markdown found → write `No repository docs found.` under Sources and continue. *Done when* every inventoried file has a status and every constraint carries a citation.

Return the absolute `grounding-docs.md` path, file counts per status, constraint count, and each Conflicts and gaps item in one line.
