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
- For either assignment, record the assigned branch and absolute path in the task checkpoint, backed by the matching ownership record in `worktrees` (integration or task key). Verify branch, HEAD and index; record original `@prevHead`, task base and starting HEAD/index. Preserve the assignment through rework and resume. Reconcile unsettled assignments against recorded ownership, start SHA, commits and evidence before reuse; ambiguous state blocks launches and publication.

## Release workspace

After a task or chore worker exits and publication or no-change is verified, release reservations. Keep the integration workspace until *Cleanup*; remove isolated worker worktrees and their local branches using *Remove workspace*.

## Integrate a result

After Phase C *Before integration* verifies the local commit against the recorded task base, settle according to the assigned workspace:

- **Integration workspace:** verified no-change or one authorized unpublished commit above the recorded start; verify the affected final tree. No cherry-pick or separate workspace removal. Failed verification → authorize rework of the unpublished commit or preserve and block. Never amend a published commit.
- **Isolated workspace:** follow the steps below.

1. Record the clean integration HEAD and *Use `git` skill: apply the Integration tactic to take the task commit into the clean integration worktree* as a tentative, uncommitted application. Several waiting → critical path first. Conflict → undo, *Integration rework*.
2. Compare tentative paths and contracts with unfinished tasks' footprints and prerequisites. Material mismatch or unusable verification → undo, save path evidence, return to the graph loop for *Replanning* in [Planning](planning.md).
3. Run the cheapest affected build/test. Success → commit the tentative application with the task commit's message and authorship (*Use `git` skill: Commits tactic*); verify one new commit and clean worktree. Failure → undo, *Integration rework*.

## Integration rework

- **Undo:** restore only the paths the application staged or conflicted, from the recorded HEAD, in index and worktree, without reset or force; verify HEAD and clean worktree. Unattributable edits → preserve, report a blocker.
- **Rebase:** orchestrator rebases the unpublished task commit onto the integration HEAD and records the new task base. Conflict → worker in edit-only mode resolves conflict files and reruns checks; after validating, the orchestrator stages the resolution and continues the rebase.
- **Code fix:** after a failed integration check, the orchestrator explicitly authorizes the worker to amend that exact unpublished commit; validate the replacement SHA per *Before integration* before retrying.
- Two-round cap applies. Only an exclusively assigned worker may amend its authorized unpublished integration-workspace commit; never rewrite published commits.

## Cleanup

Remove all remaining run-owned local task, chore and integration worktrees and branches when the outcome is `ready` or `already-satisfied`. Keep blocked work and, when the caller requests `keep worktree`, the integration worktree and its local branch. Verify every worker exited and the integration HEAD equals the verified pushed head (`BASE_COMMIT` when already satisfied). Apply *Remove workspace* to each remaining eligible workspace and recorded branch.

### Remove workspace

Verify recorded ownership, expected HEAD, cleanliness and recoverability from integrated or verified base changes. From outside the worktree, *Use `git` skill: remove the worktree using the Worktrees tactic* with its record, expected HEAD and `--recoverable`. Add `--discard-ignored` only for disposable run-owned artifacts with evidence saved outside it. Then *Use `git` skill: delete only its recorded local branch using the Branches tactic*, verifying its tip against the last verified HEAD and integrated-into SHA (the verified remote head or base for the integration branch). Confirm absence of both. Failed check or removal → preserve remaining state, report path, branch and reason. Never force or delete remote branches.

## Preserve

Never treat chore commits as task commits or mark tasks done from chore evidence. Preserve the remote integration branch (if published), draft PR, `WORKTREES_ROOT` and store. Caller owns later synchronization, review, spec closure.
