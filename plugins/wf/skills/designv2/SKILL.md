---
name: designv2
description: >-
  Run Design v2 interviews with scoped document discovery and cited fact lookups. Produce design decisions, specs, HLDs and task breakdowns.
disable-model-invocation: true
---

# Design v2

Enter through an explicit `/designv2` request or a handoff within an active Design v2 session. Load only the selected playbook.

| Route | Select for | Playbook |
|---|---|---|
| `grill` | Challenge a plan, interview domain decisions, or resolve a Wayfinder Decision topic. | [Grill](playbooks/grill.md) |
| `hld` | Create or update an authoritative high-level feature design from specs and resolved decisions. | [HLD](playbooks/hld.md) |
| `publish-hld` | Publish only the HLD Confluence page on explicit request; evidence remains local. | [Publish HLD](playbooks/publish-hld.md) |
| `spec` | Synthesize a spec or PRD from decisions or an accepted sketch. | [Spec](playbooks/spec.md) |
| `tasks` | Break a spec into implementation tasks on explicit request. | [Tasks](playbooks/tasks.md) |
| `wayfinder` | Chart or resume a decision map with a living HLD and automatic evidence work on explicit request. | [Wayfinder](playbooks/wayfinder.md) |
| `review` | Assess a technical design's gaps, risks, and implementation readiness on explicit request. | [Review](playbooks/review.md) |

1. Honor an explicit route from the user or caller. On replies to pending questions or checkpoints, continue the active route. Otherwise infer from clear intent. Ambiguous requests → ask which outcome the user wants and wait.
2. Select `tasks`, `wayfinder`, or `review` only on an explicit user request, including clear natural language relayed by a caller. Task publication requires explicit approval of the breakdown. Swarm decomposes its own work locally and does not use `tasks`. Wayfinder automatically runs in-scope factual research and proof; human choices stay interactive. Publication requires an explicit `publish-hld` request; HLD synthesis and Wayfinder completion never select it automatically.
3. Code sketches belong to the `sketch` skill. Comparing interface options, deepening a module or placing a seam belongs to the `prototype` skill's `code` route; Wayfinder invokes it for Contract design. Wayfinder retains Experiment and interface prototypes in owned result worktrees until explicit user approval; Challenge verification integrates automatically and updates fog/HLD without approval; Contract Options require user Choice. Runnable prototypes belong to the `prototype` skill; risks, unknowns and adversarial review to Challenge.
4. Select `hld` only for an explicit request to create or update a high-level design or feature design, including `/designv2 hld`. Wayfinder may select it for its living HLD and subsequent updates. A spec or design supplied as input alone does not select it.
5. Read the selected playbook fully before acting and required resources fully before use. For `hld`, the playbook prepares evidence and invokes `polish hld`; Polish owns template loading, rendering and merge checks. Wayfinder loads Grill for separate destination and breadth-first frontier interviews, one question at a time, then applies its small-effort decision before map setup. Continue standalone Grill to Spec only after a requested handoff and closing sweep. Wayfinder synchronizes confirmed outcomes automatically and retains control.

## Conditional resources

Read triggered resources fully before use; resolve from this skill directory.

| Trigger | Resource |
|---|---|
| Wayfinder tracker/local integration; Spec issue publication; Task publication | [GitHub operations](references/github.md) |
| Wayfinder topic classification | [Topic types](references/wayfinder-topic-types.md) |
| Wayfinder creation/update; HLD evolving draft | [Living document](references/living-document.md) |
| HLD or Wayfinder material risks | [Risk verification](references/risk-verification.md); use Challenge before final synthesis or through the existing Wayfinder queue |
| Grill document discovery | [Librarian prompt](agents/librarian.md) |
| Grill session state | [Session ledger](references/track-ledger.md) |
| Grill verification-scope trigger | [Verification](references/tactics-verification.md) |
| Grill external-source trigger | [External source](references/tactics-external-source.md) |
| Grill closing/handoff | [Closing sweep](references/closing-sweep.md) |

Wayfinder keeps only concerns too vague to frame as a topic in Not yet specified; precise questions/risks belong to typed topics or retained pending proposals; HLD Open Questions are user-owned presentation content. Evidence is local-only: no research/proof appendices, Confluence subpages or artifact attachments.

Wayfinder additionally reads the full Grill playbook for interviews and, after the mapped-effort decision, the full HLD orchestration playbook for the Polish handoff, using the route table above. Spec remains a separate explicitly requested route; Wayfinder does not select it as an output format.

## Work item approval

**MUST NOT** create any tracker issue or offline work-item file (Spec issue, implementation task, Wayfinder map, child, sub-issue, follow-up) before the user explicitly approves that exact proposal. Present title, labels, parent, blockers and rendered body. Prototype topics (Experiment, Contract design) also show the claim and deciding criteria or contract scope, planned artifact paths, owned worktree and the Prototype approval gate. Silence, partial feedback, corrections, passing checks, and approval of a plan, destination or earlier batch are not approval; a changed proposal needs fresh approval. Selected playbooks own batching and presentation order. Exception: `caller-auto` from a calling skill (`swarm` or `factory-mode feature`, including a passed orchestration handoff) authorizes Spec publication for that run without the approval stop; the playbooks name what still applies. A user-typed `auto` never grants it. Exception: Wayfinder writes temporary, explicitly unapproved Markdown review drafts before approval and presents clickable file links per Work item approval in its playbook. These drafts grant no tracker creation, offline backlog publication or evidence-dispatch authority.

## Principles

*Use `sharpen` skill: restate intent, using route `in your own words`.* *Use `principles` skill: apply principles named in the request or matching the task, selected route and phase before the selected playbook.* Index matches cover consumer experience, domain/type shape, seams, boundaries, concurrency and alternatives. Re-evaluate at phase changes.

## Artifact and repository contract

- Spec accepts a completed `synthesis/` package from the `sketch` skill: `sketch/` holds language-native source files with `not implemented` bodies, `module-map.md` maps them to repo-relative targets, and `rationale.md` holds usage, decisions and open questions. Never publish prototype options or scratch.
- Wayfinder retains proof evidence under `docs/prototype/<initiative-slug>/`, Research under `docs/research/<initiative-slug>/`; its playbook owns exact destinations, prototype approval and local integration. Experiment prototypes require owned worktrees and explicit payload approval before local merge. Challenge requires no approval: isolate code changes/test execution in an owned worktree, then integrate evidence and update fog/HLD automatically.
- `hld` coordinates Polish authoring of authoritative feature-design documents in `docs/ongoing/{{initiativeSlug}}.md`; `factory-mode stories` owns story breakdown.
