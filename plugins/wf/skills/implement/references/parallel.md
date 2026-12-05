# Parallel

Experimental. Use background dispatch with one task worktree per worker and one integration writer.

## Select tasks

Within free slots, exclude tasks with a `file` conflict against a reserved task. From the remaining ready tasks, choose the largest set with no pairwise file conflict. Tie-break by critical path, then most direct dependants unblocked, then longest wait. A ready task skipped in two selection rounds goes first next round if eligible. Report each skipped ready task with its file conflict (task and path) or capacity reason.

Reserve each selected task's slot and write footprint. Create its [task worktree](./worktrees.md#task-worktrees) and record `@prevHead(key)` before launch. Return control to [Execute the task graph](../SKILL.md#execute-the-task-graph) for dispatch and settlement.

## Integrate a result

1. After [Launch implementer](../agents/implementer.md) verifies the local commit against the recorded task base, apply it in the clean integration worktree with `git cherry-pick --no-commit <ticket SHA>`. When several results are waiting, prioritize the critical path. A conflict → undo the application and follow [Integration rework](#integration-rework).
2. Compare tentative paths and contracts with unfinished tasks' footprints and prerequisites. A material mismatch or unusable verification → undo, save the path evidence, and return to the graph loop for [Targeted replanning](./replanning.md).
3. Run the cheapest affected build/test. On success, use `git commit -C <ticket SHA>` and verify one new commit and a clean worktree. On failure, undo and follow [Integration rework](#integration-rework).
4. Return the commit to the graph loop for publication. Verified no-change results bypass these integration steps. After publication or verified no-change, follow [Task worktrees](./worktrees.md#task-worktrees) for cleanup.

## Integration rework

- **Undo.** The orchestrator records the clean integration HEAD before applying. Undo a tentative application with `git restore --source=<recorded integration HEAD> --staged --worktree` for only the paths it staged or conflicted; verify the original HEAD and a clean worktree. Other edits, or paths that cannot be attributed safely → preserve the worktree and report a blocker.
- **Rebase.** The orchestrator rebases the unpublished task commit onto the current integration HEAD when needed and records the new task base. On rebase conflict, launch the worker in edit-only mode to resolve the conflict files and rerun checks; after validating the edits and evidence, the orchestrator stages the resolution and continues the rebase. Verify the resulting task commit in Git.
- **Code fix.** After a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit. The worker edits, verifies, and amends in the task workspace, then returns the replacement SHA; validate it per [Launch implementer](../agents/implementer.md) before retrying integration.
- Keep the two-round rework cap and preserve blocked work. Never rewrite the integration branch or published commits.
