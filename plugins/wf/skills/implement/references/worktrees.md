# Worktrees

Orchestrator-only worktree procedures; workers run in the launch directory the orchestrator sets. Never overwrite, reset, force, or discard existing work.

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

## Task worktrees

Parallel only.

1. **Create:** *Load and follow the `git` skill to apply the Worktrees tactic to create* `TICKET_WORKTREE(key)` on `TICKET_BRANCH(key)` from the pinned integration HEAD. Save its ownership record at `RUN_DIR/worktrees/<key>.json` and record `@prevHead(key)` before launch.
2. **Remove after integration:** wait for the worker to exit and verify the task result is integrated or a verified no-change result. *Load and follow the `git` skill to apply the Worktrees tactic to remove* it using the task record and last verified task HEAD. After verified removal, confirm the local task branch still points to that HEAD, then delete only that branch with `git -C SOURCE_ROOT branch -D TICKET_BRANCH(key)` (a cherry-picked commit may not be an ancestor). Preserve and report changed refs or blocked removal.
3. Dirty, unmerged, or blocked task worktrees: preserve and report path/branch.

## Preserve integration worktree

Keep `INTEGRATION_BRANCH`, the PR, `WORKTREES_ROOT`, `WORKTREE_PATH`, `RUN_DIR`, and `EVIDENCE_ROOT` after implementation; return their absolute pointers and clean/pushed status in the [Implementation handoff](./handoff.md). The caller owns later synchronization, app verification, code review, integration worktree removal, and spec closure. Dirty, unpushed, blocked, or incomplete work stays preserved with its exact path/branch and reason.
