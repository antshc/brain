# Execution

Orchestrator-only worktree, stack-layer, and task-loop procedures. Execution is sequential: one task at a time, each becoming one stack layer. Workers run in the launch directory the orchestrator sets. Never overwrite, reset, force, or discard existing work.

## Paths

- `HARNESS_ROOT` = `preflight`'s `harness_root`: `git rev-parse --show-toplevel` from the agent session's launch folder, not the current CWD. **MUST NOT** re-resolve it from a git worktree or nested repo (e.g. code repo under `workspace/`) after a `cd`.
- `WORKTREES_ROOT` = `HARNESS_ROOT/.worktrees/<REPO>`, `<REPO>` = source repository name from `OWNER/REPO`, in both harness layouts. Never derive a root from the current worktree or `SOURCE_ROOT`.
- `INTEGRATION_BRANCH` = the new branch validated by preflight, or the exact branch from a verified resume checkpoint. It always equals the top layer once synced.
- `WORKTREE_PATH`: new run → integration branch slug as the single-segment leaf under `WORKTREES_ROOT`; resume → the recorded path.
- `LAYER_BRANCH(key)` = `<INTEGRATION_BRANCH>-<NN>-<slug>`: `NN` = two-digit stack position from 01; *Load and follow the `git` skill to name the layer branch suffix using the Branches tactic* for `<slug>` from the task title. Record it by task key in the publication checkpoint before creating the ref; reuse it on retry and resume. Chore layer slug = `chore`.
- Every resolved path stays under `WORKTREES_ROOT`; reuse existing paths or branches only after explicit resume verifies their recorded ownership.

## Integration setup

1. Verify the preflight-pinned `BASE_COMMIT` exists locally; use that SHA without fetching or re-resolving the branch. Check the path and local and remote refs. Collision → stop for verified resume, or select a unique run suffix through the naming tactic and revalidate the ref. Persist the final branch and path before launch.
2. Generate the stable run ID, then *Load and follow the `git` skill to apply the Worktrees tactic to create* `WORKTREE_PATH` on `INTEGRATION_BRANCH` from `BASE_COMMIT`, supplying the run ID, `HARNESS_ROOT`, `SOURCE_ROOT`, and repository name. Creation fails → use that tactic's blocker.
3. Persist the returned record at `RUN_DIR/worktrees/integration.json` before any worker launch. Match its path and branch to preflight.

## Integration writes

- `WORKTREE_PATH` stays on `INTEGRATION_BRANCH`. It is the sole location for implementer task commits, layer syncs, and chore.
- One writer at a time: start a writer only after the previous result is verified. No merger subagents.
- Implementer commits land directly on `INTEGRATION_BRANCH`. Review fixes land on the layer branch through `address`'s own worktree and return here by *Stack layers* sync.
- Failed or incomplete changes: preserve them and stop advancement.

## Task loop

For each task selected by the stack loop:

1. Confirm `WORKTREE_PATH` is clean, on `INTEGRATION_BRANCH`, and `HEAD` equals the previous layer tip (or `BASE_COMMIT` for the first). Record it as `@prevHead` and as the task's `layerBase`.
2. Follow *Launch implementer*. After its verification, run the cheapest affected build/test on the cumulative result plus the task's default-off toggle check from its Merge safety section. Failure → rework per the launch contract.
3. Return the verified commit to the stack loop for *Task publication*; verified no-change → record evidence per *Completion evidence* and create no layer.

## Stack layers

1. **Create.** `git -C WORKTREE_PATH branch LAYER_BRANCH(key) <verified task SHA>`; verify the ref. Never check the layer out in `WORKTREE_PATH`; `address` creates its own worktree on it.
2. **Push.** `GIT_TOOL branch push --checkout WORKTREE_PATH --repo SOURCE_REPOSITORY --remote REMOTE --name LAYER_BRANCH(key) --expected SHA --previous ABSENT --set-upstream`. Existing remote ref at the same SHA → record without pushing; any other SHA → preserve and block.
3. **Sync after address.** Fetch `REMOTE LAYER_BRANCH(key)`. Require `INTEGRATION_BRANCH` `HEAD` to be an ancestor of the fetched layer tip, then `git -C WORKTREE_PATH merge --ff-only REMOTE/LAYER_BRANCH(key)`. Verify `HEAD` equals the layer tip and the worktree is clean; record `layerTip`. Non-fast-forward or dirty → preserve and block the run.
4. A layer below the current one is never rewritten during the run.

## Preserve integration worktree

Keep `INTEGRATION_BRANCH`, every `LAYER_BRANCH`, the stack and aggregate PRs, `WORKTREES_ROOT`, `WORKTREE_PATH`, `RUN_DIR`, and `EVIDENCE_ROOT` after implementation; return their absolute pointers and clean/pushed status in the *Implementation handoff*. The caller owns later synchronization, app verification, merge, integration worktree removal, and spec closure. Dirty, unpushed, blocked, or incomplete work stays preserved with its exact path/branch and reason.
