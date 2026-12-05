# Sequential

Load only for `mode=sequential` (the default), after graph validation and integration setup. The orchestrator owns launches, *Frontier check*, and every later phase.

## Sequential Implementation

**Preconditions:** publication.md loaded; `SOURCE_ROOT`, `WORKTREE_PATH`, `INTEGRATION_BRANCH`, `BASE_BRANCH`, `BASE_COMMIT`, `INITIATIVE_ID`, and `RUN_DIR` resolved; **one** clean integration worktree and branch per worktrees *Integration writes*, no per-task branches/worktrees.

1. **Select one task.** Return control to the orchestrator for *Effective graph*; choose one in-scope, non-`hitl` task whose blockers are satisfied by its frontier and run-local completion evidence. None ready while unfinished tasks remain → return control to the orchestrator for *Frontier check*. Done when one eligible task is selected or the run stops.
2. **Record the integration tip.** Confirm `WORKTREE_PATH` is clean and on `INTEGRATION_BRANCH`; record `@prevHead` = `HEAD`. Done when the starting commit and branch are verified.
3. **Delegate.** Return control to the orchestrator for *Launch implementer* (Sequential column): a **fresh implementer subagent** in the foreground. Done when its final JSON is available.
4. **Verify the commit.** The orchestrator validates the worker's local task commit already on `INTEGRATION_BRANCH` and handles rework per *Launch implementer*; invalidated planning assumptions → *Targeted replanning* before further affected launches. A verified no-change result follows *Completion evidence* and skips step 5. Done when the commit is verified or the task is stopped.
5. **Publish** per *Task publication*.
6. **Repeat** from step 1 with a **new** implementer subagent until every eligible task is published or accounted for by verified no-change evidence; then return control to the orchestrator for *Frontier check*.
