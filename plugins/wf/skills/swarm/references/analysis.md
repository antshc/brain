# Analysis

Orchestrator launches one `planner` subagent; the orchestrator alone saves results. Covers *Analyze the graph*, *Frontier*, *Evidence*, *Replanning*, *Graph report*.

## Analyze the graph

Spawn exactly one `general-purpose` agent with `planner` as its `name` parameter (not prompt text), read-only. *Use `subagents` skill: select the `brainy` role's model and effort.* Pass [Planner prompt](../agents/planner-prompt.md) as its prompt, with pointers to the task inputs (local tasks from `tasks`; issue tasks from `graph` and `snapshots` `tickets/`), the pinned commit and the source checkout path. Spawn unavailable → stop and report the blocker; never analyze inline.

The planner returns the `planner` JSON as its only output. The orchestrator validates it against the envelope in the prompt, then alone saves it (spec artifact index: `snapshots` key `artifacts/index.json`). Invalid or incomplete → relaunch a fresh `planner` with the named defects, at most twice, then stop.

**Done when:** `planner` is saved and every task, edge, conflict is read back.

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
2. **Reanalyze.** Save evidence, affected unfinished refs, approved scope, integration tip, completed/in-flight state under `NOTES_DIR`. Rerun *Analyze the graph* with a fresh `planner` on the affected tasks at that tip, passing the current `planner` and the saved evidence as pointers.
3. **Merge** results into the full `planner`; keep unaffected entries and valid inferred edges. Recompute *Frontier*, conflicts, coverage, deferrals.
4. **Preserve** task identities, `blockedBy` edges or native blockers, completed work, approved scope; task rewrites, new scope, unknown external blockers need explicit resolution. Cycle or unresolved gap blocks affected work.
5. **Replace or block.** Capability still insufficient → block. Replace a settled worker only with evidence a fresh attempt can succeed, using Phase C *Dispatch* and the remaining rework budget. Keep original `@prevHead`; never replace a running agent, discard changes, or reset the rework count.

## Graph report

Table of task, blocked by (`none` = root), paths, conflicts with kind, per-task conflict count, covering every node; then ready frontier, critical path, deferred tasks with reason, spec artifact count (length of `graph.spec.artifacts`) or `artifacts_note`, and design sketch coverage when a sketch exists.
