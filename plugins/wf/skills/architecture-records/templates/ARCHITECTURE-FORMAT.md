# ARCHITECTURE.md Format

<!-- `ARCHITECTURE.md` is the map of the system: how the codebase is organized, the layering it follows, and the indexes of Architecture Decision Records and Crosscutting Concepts. It is the structural counterpart to `GLOSSARY.md` (which is the glossary). Keep it about *shape and rules*, not implementation detail — the detail lives in the code and in the Crosscutting Concepts it links to. -->

## Structure

<!--
ADR
“Why did we choose this approach?”
        ↓
Crosscutting Concept
“How must this approach be applied consistently?”
        ↓
Building Blocks
“Which components follow it?”
-->

```md
# {{systemName}} Overview

A 1-3 sentence summary of what the system is, its architectural style (e.g. modular monolith, volatility-based layering), and the core tech stack.

## Context

References the `GLOSSARY.md` file that defines the shared language (terms and domain concepts) used throughout this document, and the `docs/building-blocks/system-context.md` file that holds the system context and solution container diagrams.

## Building blocks

Documents the system's Deployables and their responsibilities, how they interact, and where each lives.

[Building blocks](https://docs.arc42.org/section-5/)

#### Deployables

Table of the system's Deployables. The Summary is human-facing: the block's purpose and responsibility, where it lives, and references to other resources (records, contracts, related blocks). The link is a full harness record under `docs/building-blocks/`, the repository's own documentation when that repository documents itself, or absent while the row alone suffices — this skill's `building-block` route owns which.

<!-- One row per Deployable. {{summary}}: 1-4 terse sentences on purpose and responsibility, plus links to related resources; ≤ 500 characters visible (see Summary limits). {{location}}: `workspace/{{repo}}[/subpath]` relative to this file, or an absolute path; `{{originUrl}}` optional. {{triggerCondition}}: concise, comma-separated domain phrases matched semantically against the caller's touched surface; model-only, kept in the trailing comment. -->

<!-- rows: {{rowCount}} -->

| Building block | Summary |
|---|---|
| **[{{buildingBlockName}}](docs/building-blocks/{{slug}}.md)** ({{mermaidComponentName}}) | {{summary}} Location: `{{location}}` — {{originUrl}} <!-- Trigger: {{triggerCondition}} --> |

#### Shared dependency ownership *(optional, hand-authored)*

A dependency more than one Deployable uses (a shared database, queue, cache, or package) and who owns it. Summary names the owner, consumers, and Location; scanned and matched like any index table, never synced.

| Shared dependency | Summary |
|---|---|
| {{dependencyName}} | {{summary}} Location: `{{location}}` <!-- Trigger: {{triggerCondition}} --> |

#### Terminal infrastructure boundaries *(optional, hand-authored)*

Where codebase exploration stops — a managed service, a third-party SaaS, a registry, or a reverse proxy with no further source to read.

| Boundary | Responsibility | Navigation anchor |
|---|---|---|

## Deployment View *(optional)*

References the `DEPLOYMENT.md` file that documents where the building blocks run — nodes, containers, host paths, and the connections between them. `{{deploymentTriggerSummary}}` is 1-3 keyword-dense sentences naming the hosting routel, node kinds, and runtime technologies, so an agent can decide whether to load the full document. this skill's `deployment-view` route owns the content; this section is only the pointer.

[Deployment View](DEPLOYMENT.md) — {{deploymentTriggerSummary}}

[Deployment view](https://docs.arc42.org/section-7/)

## Architecture Decision Records *(optional)*

An ADR records a point-in-time, localized decision — hard to reverse, surprising without context, and the result of a real trade-off. ADRs applying to exactly one Deployable are indexed in that block's record instead. Recording uses this skill's `adr` route.

<!-- One row per ADR. {{slug}}: file identity. {{decisionTitle}}: identical to the ADR heading; plain, unlinked text when the decision has no `docs/adr/` record yet. {{summary}}: linked ADR — 1-4 human-readable sentences stating the decision and what the record holds, ≤ 600 characters visible; unlinked ADR — {{1-3 sentences: what context required a decision, what was decided, and why.}} Include scope, optional considered options and references, ≤ 1000 characters total (see Summary limits). Keep ADRs non-technical; link to the owning architecture documentation for technical details. Trailing comment is model-only: {{triggerCondition}} = concise, comma-separated domain phrases that would naturally arise while questioning the change; {{default}} = scoped choice or keyed conditional clauses for independently settled choices, preserving conditions, exceptions, and body anchors. -->

<!-- rows: {{rowCount}} -->

| Decision | Summary |
|----------|---------|
| [{{decisionTitle}}](docs/adr/{{slug}}.md) | {{summary}} <!-- Trigger: {{triggerCondition}}. Default: {{default}} --> |
| {{decisionTitle}} | {{1-3 sentences: what context required a decision, what was decided, and why.}} <!-- Trigger: {{triggerCondition}}. Default: {{default}} --> |

## Crosscutting Concepts *(optional)*

This section describes crosscutting concepts (practices, patterns, regulations, recurring approaches). They preserve architectural consistency.

<!--
Topics: Architecture Patterns, Design & Coding Patterns, Logging & Tracing, Authorization & Authentication, Configuration, Integration & Communication, Exception & Error Handling, Parallel/Batch Processing
-->

<!-- One row per crosscutting Concept — shared business-process, structural, or operational rules. {{kind}}-{{slug}}: file identity, `{{kind}}` being `dom`, `str`, or `ops`. {{conceptTitle}}: title; plain, unlinked text when no `docs/concepts/` record exists yet. {{summary}}: 1-3 human-readable sentences on what the Concept covers and the design information it holds, ≤ 300 characters visible; an unlinked row is the whole Concept, ≤ 1000 (see Summary limits). Trailing comment is model-only: {{triggerCondition}} and {{default}} as for ADRs, preserving scope, conditions, exceptions, and body anchors. Recording uses this skill's `concept-record` route. -->

<!-- rows: {{rowCount}} -->

| Concept | Summary |
|---------|---------|
| **[{{conceptTitle}}](docs/concepts/{{kind}}-{{slug}}.md)** | {{summary}} <!-- Trigger: {{triggerCondition}}. Default: {{default}} --> |
```

## Rules

- **Shape, not steps.** Describe how the system is decomposed and the rules that hold it together. Step-by-step "how to build X" guidance belongs in a Concept (`docs/concepts/`) or the code, not here.
- **One directional layering.** State the dependency direction explicitly and the prohibited references. The arrows are the contract.
- **Grow gradually.** A simple project may keep everything in this file: every index row may stand alone, unlinked, when its Summary carries the whole block, decision, or Concept. Create a `docs/adr/`, `docs/concepts/`, or `docs/building-blocks/` record only when content outgrows its row; then link the row.
- **Summary limits.** Visible Summary only (the hidden Trigger/Default comment is uncapped), in characters. A row over its limit is drift: shorten it, or move the detail into a record and link it.

  | Row | Linked to a record | Unlinked (row is the record) |
  |---|---|---|
  | Building block / Shared dependency (incl. `Location:`) | ≤ 500 | ≤ 1000 |
  | ADR | ≤ 600 | ≤ 1000 |
  | Concept | ≤ 300 | ≤ 1000 |

  Unlinked rows suit a simple project. Create a record when content outgrows its row. Inline ADRs may include considered options without requiring a separate file.
- **Index table shape.** Every index table is exactly `{{Title}} | Summary`. Summary is for humans; Trigger condition and Default live only in the trailing `<!-- Trigger: …. Default: … -->` comment, read by the model. `Default:` is omitted for Deployables and Shared dependencies. The comment never contains `|` or `-->`; a row without it never matches.
- **Index ADRs and Concepts.** Every record in `docs/adr/` and `docs/concepts/` appears in exactly one table — here or in its single building block's record — with a matching Trigger condition. The tables are the entry point an agent scans before designing; nothing is added or retired without updating them.
- **Link, don't inline.** Once a record exists, its full content stays in `docs/adr/` or `docs/concepts/` and is *linked* from the index, so the map stays scannable.
- **Row-count marker.** Every synced index table is preceded by `<!-- rows: N -->`, N = its data-row count; **Sync index row** keeps it current. Hand-authored tables carry none.
