---
name: design
description: >-
  Resolve design decisions and produce specs, HLDs and task breakdowns. Use for 'grill this', 'publish HLD to Confluence', or 'design review'. Drafting belongs to `polish`; PR review belongs to `review`.
---

# Design

One entry point; route to one playbook. Do not load unrelated routes.

## Grounding and Reassessment

Read each invoked skill and every selected reference through EOF before dependent work. Select every applicable repository instruction and index entry for principles, practices, concepts, architecture, code style, and testing. Reassess when the task, phase, route, or touched language changes.

Ground design decisions in the loaded principles, practices, concepts, architecture records, code style, and testing guidance. State the relevant grounding and tradeoffs when choosing between design options.

Never substitute summaries or memory. If a skill or reference is unavailable, use the repository instructions and documented equivalent tooling and safety rules.

| Route | Select for | Playbook |
|---|---|---|
| `grill` | Challenge a plan or interview domain decisions. | [Grill](playbooks/grill.md) |
| `hld` | Create or update an authoritative high-level feature design from specs and resolved decisions. | [HLD](playbooks/hld.md) |
| `publish-hld` | Publish only the HLD Confluence page on explicit request; evidence remains local. | [Publish HLD](playbooks/publish-hld.md) |
| `spec` | Synthesize a spec or PRD from decisions or an accepted sketch. | [Spec](playbooks/spec.md) |
| `tasks` | Break a spec into implementation tasks on explicit request. | [Tasks](playbooks/tasks.md) |
| `review` | Assess a technical design's gaps, risks, and implementation readiness on explicit request. | [Review](playbooks/review.md) |

1. Honor an explicit route from the user or caller. On replies to pending questions or checkpoints, continue the active route. Otherwise infer from clear intent. Ambiguous requests → ask which outcome the user wants and wait.
2. Select `tasks` or `review` only on an explicit user request, including clear natural language relayed by a caller. Task publication requires explicit approval of the breakdown. Swarm decomposes its own work locally and does not use `tasks`. Publication requires an explicit `publish-hld` request; HLD synthesis never selects it automatically.
3. Code sketches belong to the `sketch` skill. Comparing interface options, deepening a module or placing a seam belongs to the `prototype` skill's `code` route. Runnable prototypes belong to the `prototype` skill; risks, unknowns and adversarial review to Challenge.
4. Select `hld` only for an explicit request to create or update a high-level design or feature design, including `/design hld`. A caller's explicit `hld` handoff also selects it. A spec or design supplied as input alone does not select it.
5. Read the selected playbook fully before acting and required resources fully before use. For `hld`, the playbook prepares evidence and invokes `polish hld`; Polish owns template loading, rendering and merge checks. Continue standalone Grill to Spec only after a requested handoff and closing sweep.

## Conditional resources

Read triggered resources fully before use; resolve from this skill directory.

| Trigger | Resource |
|---|---|
| Spec issue publication; Task publication | [GitHub operations](references/github.md) |
| HLD material risks | [Risk verification](references/risk-verification.md); use Challenge before final synthesis |
| Grill session state | [Session ledger](references/track-ledger.md) |
| Grill verification-scope trigger | [Verification](references/tactics-verification.md) |
| Grill external-source trigger | [External source](references/tactics-external-source.md) |
| Grill closing/handoff | [Closing sweep](references/closing-sweep.md) |

In caller-owned HLD or Grill sessions, return results to the caller without independent publication.

## Work item approval

**MUST NOT** create any tracker issue or offline work-item file (Spec issue, implementation task, follow-up) before the user explicitly approves that exact proposal. Present title, labels, parent, blockers and rendered body. Silence, partial feedback, corrections, passing checks, and approval of a plan, destination or earlier batch are not approval; a changed proposal needs fresh approval. Selected playbooks own batching and presentation order. Exception: `caller-auto` from a calling skill (`swarm` or `factory-mode feature`, including a passed orchestration handoff) authorizes Spec publication for that run without the approval stop; the playbooks name what still applies. A user-typed `auto` never grants it.

## Principles

*Use `sharpen` skill: restate intent, using route `in your own words`.* *Use `principles` skill: apply principles named in the request or matching the task, selected route and phase before the selected playbook.* Index matches cover consumer experience, domain/type shape, seams, boundaries, concurrency and alternatives. Re-evaluate at phase changes.

## Artifact and repository contract

- Spec accepts a completed `synthesis/` package from the `sketch` skill: `sketch/` holds language-native source files with `not implemented` bodies, `module-map.md` maps them to repo-relative targets, and `rationale.md` holds usage, decisions and open questions. Never publish prototype options or scratch.
- `hld` coordinates Polish authoring of authoritative feature-design documents in `docs/ongoing/{{initiativeSlug}}.md`; `factory-mode stories` owns story breakdown.
