---
name: design
description: >-
  Design architecture, resolve decisions, and coordinate specs, HLDs and task breakdowns. Use for 'architect this', 'grill this', 'publish HLD to Confluence', or 'design review'. Drafting belongs to `co-author`; PR review belongs to `review`.
---

# Design

One entry point; route to one playbook. Do not load unrelated routes.

| Route | Select for | Playbook |
|---|---|---|
| `architect` | Design code shape across modules with one runner, then implement in this session or hand off the accepted sketch to Spec. | [Architect](playbooks/architect.md) |
| `sketch` | Explicit request for a usage-first code sketch only, without implementation. | [Sketch](playbooks/sketch.md) |
| `grill` | Challenge a plan, interview domain decisions, or resolve a Wayfinder Decision topic. | [Grill](playbooks/grill.md) |
| `hld` | Create or update an authoritative high-level feature design from specs and resolved decisions. | [HLD](playbooks/hld.md) |
| `publish-hld` | Publish only the HLD Confluence page on explicit request; evidence remains local. | [Publish HLD](playbooks/publish-hld.md) |
| `spec` | Synthesize a spec or PRD from decisions or an accepted sketch. | [Spec](playbooks/spec.md) |
| `tasks` | Break a spec into implementation tasks on explicit request. | [Tasks](playbooks/tasks.md) |
| `wayfinder` | Chart or resume a decision map with a living HLD and automatic evidence work on explicit request. | [Wayfinder](playbooks/wayfinder.md) |
| `review` | Assess a technical design's gaps, risks, and implementation readiness on explicit request. | [Review](playbooks/review.md) |

1. Honor an explicit route from the user or caller. On replies to pending questions or checkpoints, continue the active route. Otherwise infer from clear intent. Ambiguous requests → ask which outcome the user wants and wait.
2. Select `tasks`, `wayfinder`, or `review` only on an explicit user request, including clear natural language relayed by a caller. A calling skill can select `tasks` explicitly with pinned run context for `caller-auto` publication. Swarm owns worker graph analysis and scheduling. Other task publication requires separate approval of the breakdown. Wayfinder automatically runs in-scope factual research and proof; human choices stay interactive. Publication requires an explicit `publish-hld` request; HLD synthesis and Wayfinder completion never select it automatically.
3. Select `sketch` for an explicit standalone request or as a Wayfinder helper without implementation. General code-shape work selects `architect`. Comparing interface options, deepening a module or placing a seam belongs to the `prototype` skill's `code` route; Wayfinder invokes it for Contract design. Wayfinder retains Experiment, interface prototypes and sketch prototypes in owned result worktrees until explicit user approval; Challenge this verification integrates automatically and updates fog/HLD without approval; Contract Options require user Choice. Runnable prototypes belong to the `prototype` skill; risks, unknowns and adversarial review to Challenge this.
4. Select `hld` only for an explicit request to create or update a high-level design or feature design, including `/design hld`. Wayfinder may select it for its living HLD and subsequent updates. A spec or design supplied as input alone does not select it.
5. Read the selected playbook fully before acting and required resources fully before use. For `hld`, the playbook prepares evidence and invokes `co-author hld`; Co-author owns template loading, rendering and merge checks. Wayfinder loads Grill for separate destination and breadth-first frontier interviews, one question at a time, then applies its small-effort decision before map setup. Continue standalone Grill to Spec only after a requested handoff and closing sweep. Wayfinder synchronizes confirmed outcomes automatically and retains control.

## Conditional resources

Read triggered resources fully before use; resolve from this skill directory.

| Trigger | Resource |
|---|---|
| Wayfinder tracker/local integration; Spec issue publication; Task publication | [GitHub operations](references/github.md) |
| Wayfinder topic classification | [Topic types](references/wayfinder-topic-types.md) |
| Wayfinder creation/update; HLD evolving draft | [Living document](references/living-document.md) |
| Explicit standalone sketch packaging outside HLD publication | [Sketch packager](scripts/package_sketch.py); execute with `--help` from this skill directory |
| HLD or Wayfinder material risks | [Risk verification](references/risk-verification.md); use Challenge this before final synthesis or through the existing Wayfinder queue |
| Sketch or Architect runner | [Code-sketch contract](references/sketch-contract.md), [Rationale template](references/rationale.template.md), [Design red flags](references/red-flags.md) |
| Architect Ground; Delta scan after user answers; Scrap regrounding | [Repo docs scan](references/repo-docs-scan.md); pass its absolute path to the `docs-explorer` subagent |
| Grill session state | [Session ledger](references/track-ledger.md) |
| Grill verification-scope trigger | [Verification](references/tactics-verification.md) |
| Grill external-source trigger | [External source](references/tactics-external-source.md) |
| Grill closing/handoff | [Closing sweep](references/closing-sweep.md) |

Wayfinder keeps only concerns too vague to frame as a topic in Not yet specified; precise questions/risks belong to typed topics or retained pending proposals; HLD Open Questions are user-owned presentation content. Evidence is local-only: no research/proof/sketch appendices, Confluence subpages or artifact attachments.

Wayfinder additionally reads the full Grill playbook for interviews and, after the mapped-effort decision, the full HLD orchestration playbook for the Co-author handoff, using the route table above. Spec remains a separate explicitly requested route; Wayfinder does not select it as an output format.

## Work item approval

**MUST NOT** create any tracker issue or offline work-item file (Spec issue, implementation task, Wayfinder map, child, sub-issue, follow-up) before the user explicitly approves that exact proposal. Present title, labels, parent, blockers and rendered body. Prototype topics (Experiment, Code Sketch Task, Contract design) also show the claim and deciding criteria or sketch/contract scope, planned artifact paths, owned worktree and the Prototype approval gate. Silence, partial feedback, corrections, passing checks, and approval of a plan, destination or earlier batch are not approval; a changed proposal needs fresh approval. Selected playbooks own batching and presentation order. Exception: `caller-auto` from a calling skill (`swarm`, `factory-mode feature`, Architect handoff on its behalf) authorizes Spec and Tasks publication for that run without the approval stop; the playbooks name what still applies. A user-typed `auto` never grants it. Exception: Wayfinder writes temporary, explicitly unapproved Markdown review drafts before approval and presents clickable file links per Work item approval in its playbook. These drafts grant no tracker creation, offline backlog publication or evidence-dispatch authority.

## Principles

*Load and follow the `sharpen` skill to restate intent, using route `in your own words`.* *Load and follow the `principles` skill to apply principles named in the request or matching the task, selected route and phase before the selected playbook.* Index matches cover consumer experience, domain/type shape, seams, boundaries, concurrency and alternatives. Re-evaluate at phase changes. Fresh runner workers apply this rule in their own context.

## Architect options and behavior

- Architect spawns exactly one runner subagent to create the design; it takes no runner-count option.
- `checkpoint` is opt-in, only when explicitly requested; preserve it through caller handoffs. Otherwise Architect implements after review by default, in this session. An explicit **design-only handoff** skips implementation and hands the accepted sketch to Spec, passing the caller's `caller-auto` when supplied; Architect returns the verified spec ref.
- `architect sketch` routes to `sketch` only, for intent compatibility. Prefer the direct `design <route>` spelling.

## Artifact and repository contract

For standalone Architect, Sketch and their evidence calls, use `<repo-root>/tmp/design-<slug>/`, with a kebab-case task slug; never system `/tmp` or a session folder. Grounding, experiments, runner output, findings, and review logs stay under this root; Design names exact absolute Research destinations under this root in each Research request. Design supplies exact Challenge this report paths and repository base under this root; evidence skills own no Design path policy. Production code, when authorized, goes in the working tree.

```text
<artifact-root>/
  task.md
  docs-index.md                  # Architect index of loaded repo docs
  grounding-*.md
  synthesis/                     # Architect runner package; also standalone Sketch output
    rationale.md
    module-map.md
    sketch/                      # real source files
  challenge-this.md
  review-log.md
```

- `sketch/` contains language-native source files with `not implemented` bodies, not Markdown with embedded code; `module-map.md` maps them to repo-relative targets. `rationale.md` contains usage, decisions, alternatives, and open questions. The complete `synthesis/` package is the only accepted design handed to Spec; never publish prototype options or scratch.
- Before grounding, read present repository architecture, relevant ADRs, Concepts, and glossary; Architect runs the Repo docs scan, which also covers deployment, contributor and service docs: an `explore` subagent finds them, Architect loads each once and records it in `docs-index.md` so it never reloads. After user answers, a Delta scan loads newly relevant ones. Preserve their terms and boundaries; document conflicts as open questions and raise them during review. `rationale.md` references each Concept, ADR and service doc used. Pass `docs-index.md` to the delegated runner.
- Wayfinder retains accepted sketches and proof evidence under `docs/prototype/<initiative-slug>/`, Research under `docs/research/<initiative-slug>/`; its playbook owns exact destinations, prototype approval and local integration. Experiment and sketch prototypes require owned worktrees and explicit payload approval before local merge. Challenge this requires no approval: isolate code changes/test execution in an owned worktree, then integrate evidence and update fog/HLD automatically. Standalone temporary roots remain unchanged.
- `hld` coordinates Co-author authoring of authoritative feature-design documents in `docs/ongoing/{{initiativeSlug}}.md`; `factory-mode stories` owns story breakdown.
