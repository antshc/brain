# Post-implementation

Use handoff data with explicit repo identities. Missing tools, unreadable pointers, or failed writes/read-backs → report blockers, stop dependent work, and preserve the open spec, draft PR, evidence, and partial state.

## Handoff and synchronization

1. Read `RUN_DIR/implementation-handoff.json`. Require `ready`, zero blockers, verified publication, chore `verified` or `none-needed`, and evidence for every in-scope task. Require integrated-task closure. For `base-verified` or `no-change-verified`, validate evidence SHA and tracker state. An open no-change task blocks closure but allows PR checks. *Load and follow the `github` skill to refresh spec, tasks, labels, native sub-issues, and blockers.* Keep each `OWNER/REPO#NUMBER` and refreshed graph data under `RUN_DIR`. Empty/404 or graph mismatch → stop. Defer open `hitl` tasks and dependants without implementation, evidence comments, or closure.
2. Bind handoff keys to uppercase snake case (`specRef` → `SPEC_REF`, `sourceRepository` → source repo, `headCommit` → handed-off head). Verify repo/remote, `INITIATIVE_ID`, base/head branches and `BASE_COMMIT`, and absolute harness/source/worktree/run/evidence paths. Confirm `WORKTREE_PATH` is registered under `WORKTREES_ROOT`, on `INTEGRATION_BRANCH`, at the handed-off pushed head. Resolve mismatches explicitly. Checkout, PR repo, and issue number cannot establish ownership.
3. Apply [Code comments](shipping.md#code-comments). **Synchronize before checks.** In `WORKTREE_PATH`, fetch `REMOTE INTEGRATION_BRANCH`. Use [Commit](shipping.md#commit) for run-owned pending changes. Preserve/report unrelated or incomplete work. If the remote branch is not an ancestor of `HEAD`, use `git merge --no-edit`. Never rebase, reset, or force. Resolve conflicts preserving both intents, rerun cheapest affected checks, and commit. Unresolvable → `git merge --abort`, preserve/report, stop. Push and verify clean worktree and remote head = `HEAD`. Record synchronization commits and merge result.

Serialize remediation writes in `WORKTREE_PATH`. Keep run data and evidence outside worktrees. Refresh spec/task pointers before review and retain starting head and commit range.

## Code review

Pass Publication verification. Run [Automated review](automated-review.md) from `SOURCE_ROOT` with PR URL, `RUN_DIR`, and caller limits. Use fresh detached worktrees from `SOURCE_ROOT`, excluding the integration clone/worktree. Keep this phase read-only for production code.

After the proof summary, follow the Human review handoff in [Review](../playbooks/review.md) on the initial pass only for explicitly requested human review. Reuse saved results.

Retain the automated disposition record. Exclude refuted claims only after corrective replies and applicable resolutions are verified. Keep severity and closure gates for proved/unverified concerns and prior unresolved bug/initiative findings. Unavailable proof/review, unreadable comments, stale evidence, or failed follow-up → report and keep spec open. Failed/skipped initiative review and empty proof cannot count as passed.

## Publication verification

Require all implementation, chore, and remediation work validated, committed, and pushed, a clean worktree, and remote head = `HEAD`. *Load and follow the `git` skill to push validated remediation, using Branches.* Read back each publication before proceeding.

*Load and follow the `github` skill to verify PR URL, title/body, named head/base and SHAs, draft state, checks, and coverage, using Pull requests, Checks.* Verify bracketed initiative ID in title/body, or matching legacy metadata on verified resumes. Preserve user text. Ground rationale in spec/task evidence and keep fix/evidence text separate. Require plain qualified spec and integrated-task refs. Track deferred/skipped tasks separately. Report checks as `pending`, `failed`, `absent`, or `passed`. Keep PR URL, source root, pushed head, and evidence pointers outside the worktree.

## Finalize

1. **Refresh.** Check Publication verification. Head changes invalidate affected evidence. Synchronize and rerun affected tests through the `testing` skill and automated Code review at the final head. Retain outcomes. Do not restart Address. Reopen human review only on request. Limits → record stale/incomplete evidence and keep spec open.
2. **Gate closure.** Refresh graph/labels and verify publication. Require read-back completed closure for all in-scope integrated, base-verified, or no-change-verified tasks. Require zero open `hitl` tasks, chore verified/pushed when required, passing initiative review, current test/review/proof evidence, and verified posts/follow-ups. Pending or failed required checks, unresolved bug/initiative findings, or review/proof blockers keep spec open. Report quality/smell suggestions separately. Follow-up and accepted-risk recommendations do not clear blockers.
3. **Clean up.** Preserve and report dirty, unpushed, blocked, incomplete, or unowned worktrees with exact path, branch, and reason. Otherwise *Load and follow the `git` skill to remove the integration worktree, using Worktrees* with `HARNESS_ROOT`, `SOURCE_ROOT`, `RUN_DIR/worktrees/integration.json`, and verified pushed `HEAD`. Verify task worktrees are removed or explicitly preserved. Failed removal keeps spec open. Retain `INTEGRATION_BRANCH`, PR, `WORKTREES_ROOT`, `RUN_DIR`, and `EVIDENCE_ROOT`. Cleanup creates no commits. Changed remote head invalidates closure.
4. **Close.** After all gates and cleanup, recheck head, checks, draft, coverage, and the existing plain spec ref. Preserve PR body. Close spec as completed in its owning tracker with a validation comment naming final commit, branch, and PR. Read back state, reason, and comment. Partial write → report verified state and blockers, keep spec open, and stop. Never merge or mark ready.

## Output

Spec/draft PR URLs and states, final pushed/reviewed heads, tests/evidence, automated dispositions and verified follow-ups, synchronization commits/merge result, skipped infrastructure checks, and closure/cleanup outcomes. Name failures, gaps, unfinished tasks, partial writes, and preserved paths.

Last, map every requested spec requirement/task to code, tests, docs, config, and applicable failure/compatibility evidence. Fix gaps or report deferrals.
