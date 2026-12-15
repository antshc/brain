# Post-implementation

Use handoff data with explicit repo identities. Implement delivered a stack of draft layer PRs, each already reviewed and addressed, plus one aggregate draft PR on `INTEGRATION_BRANCH` equal to the top layer. Missing tools, unreadable pointers, or failed writes/read-backs → report blockers, stop dependent work, and preserve the open spec, draft PRs, evidence, and partial state.

## Handoff and synchronization

1. Read `RUN_DIR/implementation-handoff.json`. Require `ready`, zero blockers, verified publication, chore `verified` or `none-needed`, a nonempty `stack.layers`, and evidence for every in-scope task. Require integrated-task closure. For `base-verified` or `no-change-verified`, validate evidence SHA and tracker state. An open no-change task blocks closure but allows PR checks. *Load and follow the `github` skill to refresh spec, tasks, labels, native sub-issues, and blockers.* Keep each `OWNER/REPO#NUMBER` and the refreshed tracker snapshot under `RUN_DIR`. Empty/404 or a task set different from `stack.json` → stop. A `stopped` task (open `hitl`, unverified closure, or external blocker) and the tasks above it get no implementation, evidence comments, or closure.
2. Bind handoff keys to uppercase snake case (`specRef` → `SPEC_REF`, `sourceRepository` → source repo, `headCommit` → handed-off head). Verify repo/remote, `INITIATIVE_ID`, base/head branches and `BASE_COMMIT`, and absolute harness/source/worktree/run/evidence paths. Confirm `WORKTREE_PATH` is registered under `WORKTREES_ROOT`, on `INTEGRATION_BRANCH`, at the handed-off pushed head, which equals the top layer `tip`. Resolve mismatches explicitly. Checkout, PR repo, and issue number cannot establish ownership.
3. **Verify, never write.** Fetch `REMOTE INTEGRATION_BRANCH` and every layer branch. Remote heads must equal the handed-off head and recorded layer tips. Never commit, merge, rebase, or push to a layer or `INTEGRATION_BRANCH` here: a commit outside the stack would never merge. Mismatch or dirty worktree → preserve, report the blocker, and keep the spec open.

Keep run data and evidence outside worktrees. Refresh spec/task pointers and retain the starting head and layer tips.

## Code review

Implement ran `review` routes `code` and `address` on every layer before the next one started. Do not rerun automated review. Read each layer's `review` (`posted`, `open` threads with needed action) and report open threads per layer PR.

Only for explicitly requested human review, follow the Human review handoff in [Review](../playbooks/review.md) on the requested layer PRs, using fresh detached worktrees from `SOURCE_ROOT`. Keep this phase read-only for production code. Unresolved bug/initiative findings on any layer keep the spec open.

## Publication verification

Require a clean integration worktree and remote `INTEGRATION_BRANCH` = `HEAD` = top layer tip.

*Load and follow the `github` skill to read the stack chain and verify PRs and checks, using Stacks, Pull requests, Checks.* The chain from the top layer PR lists exactly the handoff layers bottom first, each an open draft targeting the layer below (bottom → base branch). The aggregate PR targets the base branch from `INTEGRATION_BRANCH` at the handed-off head. Verify bracketed initiative ID in titles/bodies, or matching legacy metadata on verified resumes. Preserve user text. Require plain qualified spec and integrated-task refs on the aggregate. Track stopped/skipped tasks separately. Report checks per PR as `pending`, `failed`, `absent`, or `passed`. Keep PR URLs, source root, pushed heads, and evidence pointers outside the worktree.

## Finalize

1. **Refresh.** Check Publication verification. A changed remote head on any layer or the aggregate invalidates affected evidence → report it and keep the spec open; never re-sync here. Rerun affected tests through the `testing` skill only when they were skipped. Retain outcomes. Reopen human review only on request.
2. **Gate closure.** Refresh the tracker snapshot and labels and verify publication. Require read-back completed closure for all in-scope integrated, base-verified, or no-change-verified tasks. Require zero open `hitl` tasks, chore verified/pushed when required, every layer reviewed without failed reviewers, current test evidence, and verified posts/follow-ups. Pending or failed required checks, unresolved bug/initiative findings on any layer, or review blockers keep spec open. Report quality/smell suggestions separately. Follow-up and accepted-risk recommendations do not clear blockers.
3. **Clean up.** Preserve and report dirty, unpushed, blocked, incomplete, or unowned worktrees with exact path, branch, and reason. Otherwise *Load and follow the `git` skill to remove the integration worktree, using Worktrees* with `HARNESS_ROOT`, `SOURCE_ROOT`, `RUN_DIR/worktrees/integration.json`, and verified pushed `HEAD`. Failed removal keeps spec open. Retain `INTEGRATION_BRANCH`, every layer branch, all PRs, `WORKTREES_ROOT`, `RUN_DIR`, and `EVIDENCE_ROOT`. Cleanup creates no commits.
4. **Close.** After all gates and cleanup, recheck heads, checks, draft states, coverage, and the existing plain spec ref. Preserve PR bodies. Close spec as completed in its owning tracker with a validation comment naming the final commit, the stack PRs bottom first, and the aggregate PR. Read back state, reason, and comment. Partial write → report verified state and blockers, keep spec open, and stop. Never merge or mark ready.

## Output

Spec URL; stack PRs bottom first with state, review posted/open threads, and checks; aggregate draft PR URL/state; final pushed head; tests/evidence; skipped infrastructure checks; closure/cleanup outcomes. Name failures, gaps, unfinished tasks, partial writes, and preserved paths.

Last, map every requested spec requirement/task to code, tests, docs, config, and applicable failure/compatibility evidence. Fix gaps or report deferrals.
