# Analysis

Orchestrator owns planning acceptance and store writes.

## Analyze the graph

Analyze simple scopes inline. For complex new local scope, *Use `subagents` skill: select `reasoner` profile for `brainy`.* Delegate decomposition and graph analysis together using the Planner prompt, Decompose rules, spec/artifact pointers and pinned source. For existing tasks delegate analysis only when complexity warrants it. Workers read only.

Validate task identities, coverage, dependencies, conflicts and output shape before saving `tasks` (new local scope) and `planner` for every route; extract `localTasks` from delegated output into `tasks`, store remaining fields as `planner`. Keep the artifact index at `snapshots` key `artifacts/index.json`. Invalid results: correct or retry at most twice; unresolved gaps block affected work.

## Frontier

Local tasks: computed from `tasks` plus inferred edges in `planner`, never by a tracker. Issue tasks: `effective-graph` is sole authority for membership, dependencies, readiness; keep inferred blockers across native refreshes.

- **Done** = has *Evidence*. **Ready** = not done, in flight or stopped; every blocker done.
- Validate spec identity, task coverage, blocker existence, acyclicity. Cycle → reject, naming it. Missing, stale or invalid analysis → stop affected launches, reanalyze.
- Blocker lacking evidence → task blocked, never delegated; dependants deferred transitively with `blocked-by:ID`. Continue independent eligible work.
- Issue tasks: open `hitl` tasks receive no delegation, implementation, comments, or closure; dependants deferred transitively. Closed HITL blockers need proof at `BASE_COMMIT`.
- Evidence invalidating dependency, contract, footprint, verification, scope or capability assumptions → *Replanning*.

## Evidence

- Tracker closure alone proves nothing (cancelled, duplicate). Recorded implementation: match SHA and evidence to the task; *Use `git` skill: confirm the SHA is an ancestor of `BASE_COMMIT` or the validated integration tip using the Integration tactic.* Reconcile pending publication before counting a current-run commit. No reliable SHA → prove behavior with acceptance checks on the pinned base or validated tip. Record exact checked SHA and evidence pointers.
- Count verified external blockers; never bypass an unresolved one. Cancelled/duplicate issues and open HITL tasks stay unresolved until tracker evidence changes. Track unverified closed tasks without delegating them.
- **No-change** from a worker: compare its starting SHA with the current validated tip; rerun affected acceptance checks when intervening changes could affect them. Record exact SHA and criterion-to-check evidence as `base-verified` (on `BASE_COMMIT`) or `no-change-verified` (on a validated tip). Preserve tracker state; skip integration and publication. Insufficient or stale evidence → withhold completion, report the gap.

## Replanning

Only for evidence-invalidated dependencies, contracts, footprints, verification seams, scope boundaries or worker capability; routine commits never trigger it.

1. **Pause** affected launches; in-flight agents settle; preserve work and reservations; validate their results against updated prerequisites before integration.
2. **Reanalyze.** Save evidence, affected unfinished refs, approved scope, integration tip, completed/in-flight state under `NOTES_DIR`. Reanalyze affected tasks at that tip using current planner and evidence; delegate complex replanning to a fresh `brainy` agent.
3. **Merge** results into the full `planner`; keep unaffected entries and valid inferred edges. Recompute *Frontier*, conflicts, coverage, deferrals.
4. **Preserve** task identities, `blockedBy` edges or native blockers, completed work, approved scope; task rewrites, new scope, unknown external blockers need explicit resolution. Cycle or unresolved gap blocks affected work.
5. **Replace or block.** Capability still insufficient → block. Replace a settled worker only with evidence a fresh attempt can succeed, using Phase C *Dispatch* and the remaining rework budget. Keep original `@prevHead`; never replace a running agent, discard changes, or reset the rework count.

## Graph report

Summarize task outcomes, dependencies, conflicts, ready frontier, critical path, coverage and deferrals. Single-task runs require readiness and coverage only.
