# Targeted replanning

Reanalyze only evidence-invalidated dependencies, contracts, footprints, verification seams, scope boundaries, or model capability assumptions; routine commits never trigger it.

1. Pause affected launches; let in-flight agents settle, preserve work and reservations, and validate their results against updated prerequisites before integration.
2. Save evidence, affected unfinished refs, approved scope, integration tip, prior planner path, and completed/in-flight state under `NOTES_DIR`. Follow [Launch planner](../agents/planner.md) in read-only `analyze` mode with `{{analysisContext}}` pointing there and source/base pointers at that tip.
3. Merge affected recommendations into the full persisted planner envelope; retain unaffected entries and valid inferred edges; remove an inferred edge only with explicit invalidating evidence. Recompute per [Execute the task graph](../SKILL.md#execute-the-task-graph) and revalidate conflicts, coverage, model routing, and HITL propagation before resuming.
4. Preserve task identities, native blockers, completed work, and approved scope; task rewrites, new scope, or unknown external blockers require explicit resolution. A cycle or unresolved gap blocks affected work.
5. Capability still insufficient → block the task. Launch a fresh `mai-code-2`/high replacement only with settled-agent evidence, the planner's validated reason, preserved work pointers, and the remaining original rework budget. Keep its original `@prevHead`; never replace a running agent, discard changes to obtain a clean checkout, or restart the rework count.

Resume affected dispatch only after validating prerequisites and a feasible verification contract.
