# Parallel

Experimental. Load only for `mode=parallel`, after graph validation and integration setup. The orchestrator owns launches, *Frontier check*, and every later phase.

## Scope and scheduling

1. **Graph source.** Use *Effective graph* with planner footprints, conflicts, and implementer recommendations. Never invent blocker edges to represent the worker cap. Done when readiness, conflict evidence, and implementer recommendations exist for every task.
2. **Report the graph** per *Graph report*, with paths and conflicts, before the first launch.

## Parallel Implementation

1. **Slot.** Launch a task whenever it is ready (blockers verified by the effective frontier), non-`hitl`, has no `file` conflict with an in-flight task, and fewer than `MAX_PARALLEL` are in flight. `soft` conflicts never block a launch. Verify and integrate each completed task as it settles, without waiting for unrelated in-flight tasks. Keep a completed worker's slot/conflict reservation until its integration settles. Return control to the orchestrator for *Effective graph* after each validated integration and publication or verified no-change result; use only its recomputed frontier.
2. **Select.** When ready tasks outnumber free slots or file-conflict, choose the largest set with no `file` conflict among its members. Tie-break: critical path, then most direct dependants unblocked, then longest wait. A ready task skipped in two selection rounds goes first next round. Report every skipped ready task as `deferred: #N, file conflict with #M (path)`.
3. **Create the task worktree** per worktrees *Task worktrees*; record `@prevHead(key)`.
4. **Delegate.** Return control to the orchestrator for *Launch implementer* (Parallel column): one fresh background implementer per eligible task. Done when each returns its final JSON.
5. **Verify the commit.** The orchestrator validates the worker's local task commit in `TICKET_WORKTREE(key)` against its recorded base per *Launch implementer*. A verified no-change result follows *Completion evidence*, including revalidation when intervening changes affect its checks, and skips steps 6–9.
6. **Apply.** In the clean integration worktree, one verified task at a time (critical path first), the orchestrator applies `git cherry-pick --no-commit <ticket SHA>`. Conflict → undo the tentative application and run *Integration rework*.
7. **Re-check assumptions.** Before committing, compare the tentative paths/contracts with unfinished tasks' footprints and prerequisites. Material mismatch or unusable verification → undo the tentative application and return control to the orchestrator for *Targeted replanning*; pass integrated paths as a pointer.
8. **Verify and integrate.** Run the cheapest affected build/test on the tentative application. Success → the orchestrator uses `git commit -C <ticket SHA>` and verifies one new commit and a clean worktree. Failure → undo the tentative application and run *Integration rework*.
9. **Publish** per *Task publication*.
10. **Clean the task worktree** per worktrees *Task worktrees*.

Done when each integrated task has exactly one serialized cherry-picked commit, writers stayed isolated, and task branches/worktrees are removed or reported. Once the frontier is exhausted, return control to the orchestrator for *Frontier check*.

### Integration rework

- **Undo.** The orchestrator records the clean integration HEAD before applying. Undo a tentative application with `git restore --source=<recorded integration HEAD> --staged --worktree` for only the paths it staged or conflicted; verify the original HEAD and a clean worktree. Other edits, or paths that cannot be attributed safely → preserve the worktree and report a blocker.
- **Rebase.** The orchestrator rebases the unpublished task commit onto the current integration HEAD when needed and records the new task base. On rebase conflict, launch the worker in edit-only mode to resolve the conflict files and rerun checks; after validating the edits and evidence, the orchestrator stages the resolution and continues the rebase. Verify the resulting task commit in Git.
- **Code fix.** After a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit. The worker edits, verifies, and amends in the task workspace, then returns the replacement SHA; validate it per *Launch implementer* before retrying integration.
- Keep the two-round rework cap and preserve blocked work. Never rewrite the integration branch or published commits.

## Readiness example

A and B have no blockers; C is blocked only by A. Start A and B when capacity permits. After A is verified, integrated, checked, and published, C may start while B still runs, provided C has no file conflict with an in-flight task. A finished worker alone does not satisfy its dependants. No task ready but workers in flight → wait for a result; report a blocked frontier only when no worker can make progress.
