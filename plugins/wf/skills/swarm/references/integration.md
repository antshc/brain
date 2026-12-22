# Integration

Orchestrator only. Worktree paths, scheduling, integration of task results. Never overwrite, reset, force, or discard existing work; dirty, unmerged, blocked work stays preserved and reported with path and branch.

## Paths

- `HARNESS_ROOT` = preflight's `harness_root`, resolved once from the session launch folder (*Use `git` skill: resolve the checkout root using the Repository tactic*). **MUST NOT** re-resolve from a worktree or nested repo after a `cd`.
- `WORKTREES_ROOT` = `HARNESS_ROOT/.worktrees/<REPO>`, `<REPO>` from source `OWNER/REPO`. Never derive it from the current worktree or `SOURCE_ROOT`.
- `INTEGRATION_BRANCH` = branch validated by preflight, or from a verified resume checkpoint. `WORKTREE_PATH` = its slug as leaf under `WORKTREES_ROOT`; resume → recorded path.
- Task worktrees: one stable ordinal per task ID; *Use `git` skill: name the worker branch suffix using the Branches tactic*; slug = worktree leaf. Record branch and path by task key in the checkpoint before creation; reuse for retries and resume.
- Reuse existing paths or branches only after resume verifies recorded ownership.

## Integration setup

1. Verify the pinned `BASE_COMMIT` exists locally; no fetch or re-resolve. Path or ref collision → stop for verified resume, or pick a unique run suffix via the naming tactic and revalidate.
2. *Use `git` skill: apply the Worktrees tactic to create* `WORKTREE_PATH` on `INTEGRATION_BRANCH` from `BASE_COMMIT`, with stable run ID, `HARNESS_ROOT`, `SOURCE_ROOT`, repository name.
3. Save the returned record in `worktrees` under `integration` before any launch; match path and branch to preflight.

`WORKTREE_PATH` is the sole location for integrated commits and publishing; one writer at a time; no merger subagents; implementers never write there.

## Select tasks

Exclude tasks with a `file` conflict against a reserved task; choose the largest remaining set with no pairwise file conflict. Tie-break: critical path, most direct dependants unblocked, longest wait. A ready task skipped in two rounds goes first next eligible round. Report each skipped ready task with its conflict (task, path).

Reserve each selected task's footprint; create its worktree (*Task worktrees*); return to the graph loop for dispatch.

## Task worktrees

1. **Create:** *Use `git` skill: apply the Worktrees tactic to create* `TICKET_WORKTREE(key)` on `TICKET_BRANCH(key)` from the pinned integration HEAD. Save ownership in `worktrees` under `<key>`; record `@prevHead(key)`.
2. **Remove** after worker exit and verified integration or no-change: *Use `git` skill: apply the Worktrees tactic to remove* it with the task record and last verified task HEAD. Then confirm the task branch still points there and *Use `git` skill: delete only `TICKET_BRANCH(key)` in `SOURCE_ROOT` using the Branches tactic*; an applied commit may not be an ancestor of the integration tip, so blocked deletion is reported, never forced.

## Integrate a result

1. After Phase C *Before integration* verifies the local commit against the recorded task base, record the clean integration HEAD and *Use `git` skill: apply the Integration tactic to take the ticket commit into the clean integration worktree* as a tentative, uncommitted application. Several waiting → critical path first. Conflict → undo, *Integration rework*.
2. Compare tentative paths and contracts with unfinished tasks' footprints and prerequisites. Material mismatch or unusable verification → undo, save path evidence, return to the graph loop for *Replanning* in [Analysis](analysis.md).
3. Run the cheapest affected build/test. Success → commit the tentative application with the ticket commit's message and authorship (*Use `git` skill: Commits tactic*); verify one new commit and clean worktree. Failure → undo, *Integration rework*.

## Integration rework

- **Undo:** restore only the paths the application staged or conflicted, from the recorded HEAD, in index and worktree, without reset or force; verify HEAD and clean worktree. Unattributable edits → preserve, report a blocker.
- **Rebase:** orchestrator rebases the unpublished task commit onto the integration HEAD and records the new task base. Conflict → worker in edit-only mode resolves conflict files and reruns checks; after validating, the orchestrator stages the resolution and continues the rebase.
- **Code fix:** after a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit; validate the replacement SHA per *Before integration* before retrying.
- Two-round cap applies. Never rewrite the integration branch or published commits.

## Cleanup

Default: remove `WORKTREE_PATH`. Keep it when the caller requests `keep worktree` or the outcome is `blocked`. Require every worker exited, outcome `ready` or `already-satisfied`, a clean worktree, and HEAD = the verified pushed head (`BASE_COMMIT` when already satisfied). From outside it, *Use `git` skill: apply the Worktrees tactic to remove* it with the `integration` record, expected HEAD and `--recoverable`. Any worktree this run removes: add `--discard-ignored` only for disposable run-owned artifacts with evidence saved outside it. Failed check or removal → preserve, report path and reason.

## Preserve

Never treat chore commits as task commits or advance closure from chore evidence. After implementation keep `INTEGRATION_BRANCH`, PR, `WORKTREES_ROOT`, store; `WORKTREE_PATH` follows *Cleanup*. Caller owns later synchronization, review, spec closure.
