# Execution

Orchestrator-only worktree and execution-mode procedures. Every run follows *Paths*, *Integration setup*, *Integration writes*, and *Preserve integration worktree*; follow only the chosen mode's section, *Sequential* or *Parallel*. Workers run in the launch directory the orchestrator sets. Never overwrite, reset, force, or discard existing work.

## Paths

- `HARNESS_ROOT` = `preflight`'s `harness_root`: `git rev-parse --show-toplevel` from the agent session's launch folder, not the current CWD. **MUST NOT** re-resolve it from a git worktree or nested repo (e.g. code repo under `workspace/`) after a `cd`.
- `WORKTREES_ROOT` = `HARNESS_ROOT/.worktrees/<REPO>`, `<REPO>` = source repository name from `OWNER/REPO`, in both harness layouts. Never derive a root from the current worktree or `SOURCE_ROOT`.
- `INTEGRATION_BRANCH` = the new branch validated by preflight, or the exact branch from a verified resume checkpoint.
- `WORKTREE_PATH`: new run → integration branch slug as the single-segment leaf under `WORKTREES_ROOT`; resume → the recorded path.
- Parallel only: assign unused stable worker ordinals, one per qualified task. *Load and follow the `git` skill to name the worker branch suffix using the Branches tactic*; use the resulting slug as the worktree leaf. Record the exact branch and path by task key in the publication checkpoint before creating the worktree; reuse that mapping for retries and resume. Recover a legacy mapping from its verified worktree record before reuse.
- Every resolved path stays under `WORKTREES_ROOT`; reuse existing paths or branches only after explicit resume verifies their recorded ownership.

## Integration setup

1. Verify the preflight-pinned `BASE_COMMIT` exists locally; use that SHA without fetching or re-resolving the branch. Check the path and local and remote refs. Collision → stop for verified resume, or select a unique run suffix through the naming tactic and revalidate the ref. Persist the final branch and path before launch.
2. Generate the stable run ID, then *Load and follow the `git` skill to apply the Worktrees tactic to create* `WORKTREE_PATH` on `INTEGRATION_BRANCH` from `BASE_COMMIT`, supplying the run ID, `HARNESS_ROOT`, `SOURCE_ROOT`, and repository name. Creation fails → use that tactic's blocker.
3. Persist the returned record at `RUN_DIR/worktrees/integration.json` before any worker launch. Match its path and branch to preflight.

## Integration writes

- `WORKTREE_PATH` is the sole location for integrated task commits, publishing, and chore.
- One writer at a time: start a writer only after the previous result is verified. No merger subagents.
- Sequential: each verified task commit lands directly on `INTEGRATION_BRANCH`.
- Parallel: implementers write only in their task worktrees, never here; the orchestrator applies verified task commits here one at a time and commits after the integration check.
- Failed or incomplete changes: preserve them and stop advancement.

## Sequential

Use one integration worktree and branch. Use foreground dispatch. For each task selected by the graph loop, confirm `WORKTREE_PATH` is clean and on `INTEGRATION_BRANCH`; record its `HEAD` as `@prevHead`.

After *Launch implementer* verifies a task commit already on the integration branch, check the cumulative result there. Return the verified result to the graph loop for publication or recording no-change evidence. Preserve unsafe integration state as specified in the launch contract.

## Parallel

Experimental. Use background dispatch with one task worktree per worker and one integration writer.

### Select tasks

Within free slots, exclude tasks with a `file` conflict against a reserved task. From the remaining ready tasks, choose the largest set with no pairwise file conflict. Tie-break by critical path, then most direct dependants unblocked, then longest wait. A ready task skipped in two selection rounds goes first next round if eligible. Report each skipped ready task with its file conflict (task and path) or capacity reason.

Reserve each selected task's slot and write footprint. Create its worktree per *Task worktrees* and record `@prevHead(key)` before launch. Return control to the graph loop for dispatch and settlement.

### Integrate a result

1. After *Launch implementer* verifies the local commit against the recorded task base, apply it in the clean integration worktree with `git cherry-pick --no-commit <ticket SHA>`. When several results are waiting, prioritize the critical path. A conflict → undo the application and follow *Integration rework*.
2. Compare tentative paths and contracts with unfinished tasks' footprints and prerequisites. A material mismatch or unusable verification → undo, save the path evidence, and return to the graph loop for *Targeted replanning*.
3. Run the cheapest affected build/test. On success, use `git commit -C <ticket SHA>` and verify one new commit and a clean worktree. On failure, undo and follow *Integration rework*.
4. Return the commit to the graph loop for publication. Verified no-change results bypass these integration steps. After publication or verified no-change, follow *Task worktrees* for cleanup.

### Integration rework

- **Undo.** The orchestrator records the clean integration HEAD before applying. Undo a tentative application with `git restore --source=<recorded integration HEAD> --staged --worktree` for only the paths it staged or conflicted; verify the original HEAD and a clean worktree. Other edits, or paths that cannot be attributed safely → preserve the worktree and report a blocker.
- **Rebase.** The orchestrator rebases the unpublished task commit onto the current integration HEAD when needed and records the new task base. On rebase conflict, launch the worker in edit-only mode to resolve the conflict files and rerun checks; after validating the edits and evidence, the orchestrator stages the resolution and continues the rebase. Verify the resulting task commit in Git.
- **Code fix.** After a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit. The worker edits, verifies, and amends in the task workspace, then returns the replacement SHA; validate it per *Launch implementer* before retrying integration.
- Keep the two-round rework cap and preserve blocked work. Never rewrite the integration branch or published commits.

### Task worktrees

1. **Create:** *Load and follow the `git` skill to apply the Worktrees tactic to create* `TICKET_WORKTREE(key)` on `TICKET_BRANCH(key)` from the pinned integration HEAD. Save its ownership record at `RUN_DIR/worktrees/<key>.json` and record `@prevHead(key)` before launch.
2. **Remove after integration:** wait for the worker to exit and verify the task result is integrated or a verified no-change result. *Load and follow the `git` skill to apply the Worktrees tactic to remove* it using the task record and last verified task HEAD. After verified removal, confirm the local task branch still points to that HEAD, then delete only that branch with `git -C SOURCE_ROOT branch -D TICKET_BRANCH(key)` (a cherry-picked commit may not be an ancestor). Preserve and report changed refs or blocked removal.
3. Dirty, unmerged, or blocked task worktrees: preserve and report path/branch.

## Preserve integration worktree

Keep `INTEGRATION_BRANCH`, the PR, `WORKTREES_ROOT`, `WORKTREE_PATH`, `RUN_DIR`, and `EVIDENCE_ROOT` after implementation; return their absolute pointers and clean/pushed status in the *Implementation handoff*. The caller owns later synchronization, app verification, code review, integration worktree removal, and spec closure. Dirty, unpushed, blocked, or incomplete work stays preserved with its exact path/branch and reason.
