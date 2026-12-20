# How

Explain current behavior from documentation and executing code. The router owns synthesis; the `how` worker supplies evidence.

## Depth

| Depth | Select when | Agent type | Role |
|---|---|---|---|
| Quick | Focused grounding or lookup; one bounded pass | `explore` | `how` |
| Thorough | Complex, cross-boundary, explicit inspection or package/runtime claim | `general-purpose` | `how` |

Honor explicit depth; otherwise choose Quick for focused questions, Thorough for deep inspection. Quick uses Explore's built-in instructions; return gaps rather than escalating. A focused pass does not prove exhaustive absence.

## Workflow

1. Frame target and observable outcome. Unknown topology → scoped discovery of deployables, functional slices, triggers and ownership; known narrow target → combine discovery and tracing.
2. Spawn the selected agent type through the shared recipe, resolving the `how` role via `subagents` skill for either depth. Pass Worker brief. For Thorough only, load Thorough and relevant Lenses, including applicable Behavior, Flow and Data probes. Default evidence includes documentation and code. Split independent angles when beneficial; keep dependent traces ordered.
3. Verify deciding evidence. Thorough gaps → fresh bounded worker; provider semantics or live values → Web inline evidence within the How answer. Preserve missing proof, consequence and next check. Quick stops after its bounded pass.
4. Model-optimized → merge cited worker evidence and apply Delivery. Human → write Explanation and apply Delivery.

## Worker brief

Investigate the assigned question using both documentation and code in the supplied local checkouts. Inputs: original question and Frame, bounded angle, depth, applicable probes, prior evidence, runtime authorization and target where applicable. Name known symbols/literals and both ends of a flow in user or source terms. Preserve framing and spelling.

- Inspect requested worktree/ref; report unavailable checkouts without substitution or remote lookup, clone or fetch.
- Read relevant indexes and governing ADRs, Concepts, building-block records and linked contracts; match Trigger conditions to question and touched terms/paths. Use documentation to guide source discovery. Respect exceptions and ownership; distinguish intent from actual behavior.
- Read-only: source, docs and Git history; no builds, restores or repository changes. Thorough permits only its specified cache/tool operations and authorized safe runtime checks.

Return concise cited Markdown:

- Answer; decisive `path:line` facts, assumptions, unknowns and verification steps; source revision and in-scope working-tree changes.
- Reusable types, functions, patterns and architecture constraints.
- Consulted documentation indexes and coverage (index-only vs opened record bodies), matched triggers, opened records, newly touched terms/paths and drift. Delegated reads are not validated index counts; cite both anchors on conflict. Caller owns its ledger.
- Scope, branches, boundaries, package/runtime evidence where relevant; gaps, consequences and exact next checks. Separate static possibilities from runtime observations.

## Explanation

Lead with Answer, then How it works from trigger to outcome, introducing domain terms where needed. Integrate behavior, handoffs, persistence, provider selection, failure and package evidence at the deciding step. Add locations, edge cases, runtime observations and unknowns only when useful. Write for a senior engineer new to the area, not as annotated source.

Cite each material claim with filename links and visible line ranges, e.g. `[orders.py](../../src/orders.py#L42):L42-54`; inline uses absolute links; permalinks pin revision. Resolve relative links from report location.

Choose prose/table when clearer; diagram only if it improves explanation. *Use `doc-diagram` skill: create architecture or behavior diagram.* Ownership/topology → container or swimlane; cross-deployable flow → swimlane with one lane per deployable and labeled contracts; temporal ordering → sequence; selection/failure → flowchart; data shape → table/class. Show confirmed edges and labeled gaps.
