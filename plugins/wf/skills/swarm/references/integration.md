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

`WORKTREE_PATH` is the sole location for integrated commits and publishing; one writer at a time; no merger subagents; workers may write there only under exclusive assignment.

## Assign workspaces

Prefer the integration worktree for an entire in-scope graph of one task; otherwise use isolated task worktrees. Parallelize only when independent work offsets coordination cost. Schedule ready tasks with non-conflicting write scopes; reserve footprints until settlement, prioritize critical dependencies, avoid starvation. Soft conflicts are advisory; file conflicts never become blocker edges.

- Integration assignment: no other writer until the worker exits. Do not assign the integration worktree to multiple tasks. Scope expansion → preserve and resolve current work before starting a new run.
- Isolated assignment: *Use `git` skill: create the task worktree from the pinned integration HEAD* using the Worktrees tactic. Store ownership under the task key; chore workers always use isolated worktrees.
- For either assignment, record the assigned branch and absolute path in the ticket checkpoint, backed by the matching ownership record in `worktrees` (integration or task key). Verify branch, HEAD and index; record original `@prevHead`, task base and starting HEAD/index. Preserve the assignment through rework and resume. Reconcile unsettled assignments against recorded ownership, start SHA, commits and evidence before reuse; ambiguous state blocks launches and publication.

## Release workspace

After worker exit and verified publication or no-change, release reservations. Keep the integration workspace for handoff; for isolated assignments use the Worktrees tactic to remove the recorded workspace and verify its branch still points to the last verified worker HEAD before deleting only that branch. Blocked deletion → report, never force.

## Integrate a result

After Phase C *Before integration* verifies the local commit against the recorded task base, settle according to the assigned workspace:

- **Integration workspace:** verified no-change or one authorized unpublished commit above the recorded start; verify the affected final tree. No cherry-pick or separate workspace removal. Failed verification → authorize rework of the unpublished commit or preserve and block. Never amend a published commit.
- **Isolated workspace:** follow the steps below.

1. Record the clean integration HEAD and *Use `git` skill: apply the Integration tactic to take the ticket commit into the clean integration worktree* as a tentative, uncommitted application. Several waiting → critical path first. Conflict → undo, *Integration rework*.
2. Compare tentative paths and contracts with unfinished tasks' footprints and prerequisites. Material mismatch or unusable verification → undo, save path evidence, return to the graph loop for *Replanning* in [Planning](planning.md).
3. Run the cheapest affected build/test. Success → commit the tentative application with the ticket commit's message and authorship (*Use `git` skill: Commits tactic*); verify one new commit and clean worktree. Failure → undo, *Integration rework*.

## Integration rework

- **Undo:** restore only the paths the application staged or conflicted, from the recorded HEAD, in index and worktree, without reset or force; verify HEAD and clean worktree. Unattributable edits → preserve, report a blocker.
- **Rebase:** orchestrator rebases the unpublished task commit onto the integration HEAD and records the new task base. Conflict → worker in edit-only mode resolves conflict files and reruns checks; after validating, the orchestrator stages the resolution and continues the rebase.
- **Code fix:** after a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit; validate the replacement SHA per *Before integration* before retrying.
- Two-round cap applies. Only an exclusively assigned worker may amend its authorized unpublished integration-workspace commit; never rewrite published commits.

## Cleanup

Default: remove `WORKTREE_PATH`. Keep it when the caller requests `keep worktree` or the outcome is `blocked`. Require every worker exited, outcome `ready` or `already-satisfied`, a clean worktree, and HEAD = the verified pushed head (`BASE_COMMIT` when already satisfied). From outside it, *Use `git` skill: apply the Worktrees tactic to remove* it with the `integration` record, expected HEAD and `--recoverable`. Any worktree this run removes: add `--discard-ignored` only for disposable run-owned artifacts with evidence saved outside it. Failed check or removal → preserve, report path and reason.

## Preserve

Never treat chore commits as task commits or advance closure from chore evidence. After implementation keep `INTEGRATION_BRANCH`, PR, `WORKTREES_ROOT`, store; `WORKTREE_PATH` follows *Cleanup*. Caller owns later synchronization, review, spec closure.
