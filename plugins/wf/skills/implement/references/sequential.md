# Sequential

Use one integration worktree and branch. Use foreground dispatch. For each task selected by the [graph loop](../SKILL.md#execute-the-task-graph), confirm `WORKTREE_PATH` is clean and on `INTEGRATION_BRANCH`; record its `HEAD` as `@prevHead`.

After [Launch implementer](../agents/implementer.md) verifies a task commit already on the integration branch, check the cumulative result there. Return the verified result to the graph loop for publication or recording no-change evidence. Preserve unsafe integration state as specified in the launch contract.
