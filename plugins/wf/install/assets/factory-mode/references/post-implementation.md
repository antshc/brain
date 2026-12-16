# Post-implementation

## Contents

- Handoff and synchronization
- Reconstructed handoff
- Integration worktree state
- Code review
- Address handoff
- Publication verification
- PR stack
- Finalize
- Attention list
- Output

Use handoff data with explicit repo identities. Swarm delivered one draft PR on `INTEGRATION_BRANCH`; Review and Address run on it; *PR stack* then splits it into stacked layer PRs and the PR becomes the aggregate. Missing tools, unreadable pointers, or failed writes/read-backs → report blockers, stop dependent work, and preserve the open spec, draft PR, evidence, and partial state.

## Handoff and synchronization

1. Read `RUN_DIR/implementation-handoff.json`. Missing or unreadable with an existing PR → run *Reconstructed handoff*, skip this step's `ready`/closure requirements, keep spec open, continue. Otherwise require `ready`, zero blockers, verified publication, and evidence for every in-scope task. Require integrated-task closure. For `base-verified` or `no-change-verified`, validate evidence SHA and tracker state. An open no-change task blocks closure but allows PR checks. *Load and follow the `github` skill to refresh spec, tasks, labels, native sub-issues, and blockers.* Keep each `OWNER/REPO#NUMBER` and refreshed graph data under `RUN_DIR`. Empty/404 or graph mismatch → stop. Defer open `hitl` tasks and dependants without implementation, evidence comments, or closure.
2. Bind handoff keys to uppercase snake case (`specRef` → `SPEC_REF`, `sourceRepository` → source repo, `headCommit` → handed-off head). Verify repo/remote, `INITIATIVE_ID`, base/head branches and `BASE_COMMIT`, and absolute harness/source/worktree/run/evidence paths. Verify ownership and the handed-off pushed head per *Integration worktree state*. Missing or mismatched record → preserve and report. Checkout, PR repo, and issue number cannot establish ownership.
3. Apply [Code comments](shipping.md#code-comments). **Synchronize before checks.** In `WORKTREE_PATH`, fetch `REMOTE INTEGRATION_BRANCH`. Use [Commit](shipping.md#commit) for run-owned pending changes. Preserve/report unrelated or incomplete work. If the remote branch is not an ancestor of `HEAD`, use `git merge --no-edit`. Never rebase, reset, or force. Resolve conflicts preserving both intents, rerun cheapest affected checks, and commit. Unresolvable → `git merge --abort`, preserve/report, stop. Push and verify clean worktree and remote head = `HEAD`. Record synchronization commits and merge result.

Serialize remediation writes in `WORKTREE_PATH`, except the single owned Address worktree under *Address handoff*; never run both writers concurrently. Keep run data and evidence outside worktrees. Refresh spec/task pointers before review and retain starting head and commit range.

## Reconstructed handoff

Rebuild the handoff from remote truth; never stop the run for a missing file.

- *Load and follow the `github` skill to read pull requests and checks* for the PR: head/base names and SHAs, title, body, linked spec and task issues. Bind `sourceRepository`, `remote` (verified `origin`), `integrationBranch` = head name, `baseBranch`, `headCommit` = PR head, `baseCommit` = merge base, `initiativeId` from the title/body marker, `specRef` from the body. `WORKTREE_PATH` = registered worktree on `integrationBranch` from `git worktree list`, else none. `EVIDENCE_ROOT` = verified prior run's recorded evidence path, otherwise `HARNESS_ROOT/tmp/<repo>.evidence`; `<repo>` = source repository name, never the tracker or current CWD.
- Write `RUN_DIR/implementation-handoff.reconstructed.json` with `status: reconstructed`, each field's source, and unknown fields as `null`. Log it in the trail.
- Task closure unknown → keep spec open; continue checks on the actual PR.
- No ownership record → treat the integration worktree as user-owned: no removal, no branch deletion. Address needing that branch → record blocker, skip *Address handoff*, continue to *Finalize*. No worktree → review uses detached worktrees from `SOURCE_ROOT` only.

## Integration worktree state

*Load and follow the `git` skill to inspect verified worktree lifecycle using Worktrees Inspect*, with `HARNESS_ROOT`, `SOURCE_ROOT`, and `RUN_DIR/worktrees/integration.json`. Inspect alone does not establish ownership. Match the record's path, branch, nonempty owner/token, Git directory and common directory to the inspection, source repository and non-symlink `brain-worktree.json` in the linked Git directory; require exact record/marker equality, registration, expected current HEAD and an unlocked worktree. The record's creation HEAD may differ from the expected current HEAD.

Classify tracked changes, untracked files, submodule state, ignored files, hidden index flags and in-progress Git operations separately. Tracked or untracked changes, hidden flags, active operations, missing ownership evidence, or ambiguous state → preserve and report. Ignored files alone are not a failure. Before removal, inventory every ignored entry: only confirmed disposable, run-owned artifacts with evidence saved outside the worktree permit `--discard-ignored`; unknown or user-owned files block removal. Worktrees Remove rechecks ownership, expected HEAD, state and recoverability.

Run-owned integration branch with no upstream → verify the freshly fetched `REMOTE/INTEGRATION_BRANCH` equals the published head, then `git -C "$WORKTREE_PATH" branch --set-upstream-to="$REMOTE/$INTEGRATION_BRANCH" "$INTEGRATION_BRANCH"` and read it back. Existing tracking must identify the same source repository and head; never overwrite conflicting tracking. Missing remote ref, mismatch, or unowned branch → stop and preserve.

## Code review

Pass Publication verification. Run [Automated review](automated-review.md) from `SOURCE_ROOT` with PR URL, `RUN_DIR`, and caller limits. Use fresh detached worktrees from `SOURCE_ROOT`, excluding the integration clone/worktree. Keep this phase read-only for production code.

After the proof summary, follow the Human review handoff in [Review](../playbooks/review.md) on the initial pass only for explicitly requested human review. Reuse saved results.

Retain the automated disposition record. Exclude refuted claims only after corrective replies and applicable resolutions are verified. Keep severity and closure gates for proved/unverified concerns and prior unresolved bug/initiative findings. Unavailable proof/review, unreadable comments, stale evidence, or failed follow-up → report and keep spec open. Failed/skipped initiative review and empty proof cannot count as passed.

## Address handoff

`review` `address` creates its own worktree on the PR head branch and later deletes that local branch; `git` Worktrees Create rejects an existing local branch. Hand off the run-owned integration branch without concurrent writers:

1. From `SOURCE_ROOT`, *Load and follow the `review` skill to group and investigate PR comments, apply fixes, and reply to every thread, using route `address`*, passing bound absolute `HARNESS_ROOT` as launch-context harness root; never infer it from `SOURCE_ROOT` or CWD. Run its read-only rerun gate first; honor `skip`, `stop`, and waiting-only outcomes without releasing the integration worktree. Actionable work → keep the gate's PR head SHA and branch; continue only when the branch is `INTEGRATION_BRANCH`.
2. Verify ownership, branch, HEAD, and file classes per *Integration worktree state*. Confirm local head, gate head, and freshly read remote PR head match, all changes published, evidence outside the worktree, no writers remain, branch run-owned and recoverable from that remote head. Verify `origin` matches `REMOTE` repository and head; ensure tracking permits safe `git branch -d`. Save the original record and head under `RUN_DIR/worktrees/`. Changes, non-disposable ignored files, unowned, unpublished, changed-head, or uncertain state → preserve, report, stop.
3. From outside the worktree, *Load and follow the `git` skill to remove the worktree, using Worktrees* Remove with the ownership record, expected head and `--recoverable`; `--discard-ignored` only for verified disposable run-owned files with evidence saved. Confirm removal. Re-read the remote head; then *Load and follow the `git` skill to delete the branch, using Branches* Delete for the run-owned local branch with expected and integrated-into SHAs = the verified published head. Confirm absence. Any failure or ref change → preserve remaining state, report partial handoff; never force or delete a user-owned branch.
4. Continue the same Address run through setup, fixes, replies, and its own cleanup; its worktree is the sole remediation writer. Retain its ownership record and verified final local and remote head before cleanup. Failed verification → stop and preserve changes, branch, and worktree; skip Address's `git checkout --` rollback. Keep waiting, product-owner, and reply rules; resolve fixed threads per Feature Address.
5. After Address verifies removal of its worktree and local branch, fetch and read back its final published head; require it to match the retained head, else preserve and report. Recreate `WORKTREE_PATH` and `INTEGRATION_BRANCH` at that head with `git` Worktrees Create and a new ownership record at `RUN_DIR/worktrees/integration.json`; verify path, branch, head, cleanliness, and tracking per *Integration worktree state*. Collision or mismatch → stop and preserve. Restore the integration worktree as sole writer.

Never discard failed changes, detach, reset, prune, or force. Blocked or partial handoff keeps the spec open and reports the exact worktree, record, branch, PR and head. After success, *Finalize* synchronizes and repeats review for any changed head.

## Publication verification

Require all implementation and remediation work validated, committed, and pushed, a clean worktree, and remote head = `HEAD`. *Load and follow the `git` skill to push validated remediation, using Branches.* Read back each publication before proceeding.

*Load and follow the `github` skill to verify PR URL, title/body, named head/base and SHAs, draft state, checks, and coverage, using Pull requests, Checks.* Verify bracketed initiative ID in title/body, or matching legacy metadata on verified resumes. Preserve user text. Ground rationale in spec/task evidence and keep fix/evidence text separate. Require plain qualified spec and integrated-task refs. Track deferred/skipped tasks separately. Report checks as `pending`, `failed`, `absent`, or `passed`. Keep PR URL, source root, pushed head, and evidence pointers outside the worktree.

## PR stack

Run after Address, on the verified, reviewed PR head, with no writer in `WORKTREE_PATH`. *Load and follow the `pr-stack` skill to split one pull request into a stack of safely mergeable draft PRs linked with gh stack, adding default-off feature toggles* with the PR URL, `HARNESS_ROOT`, `SOURCE_ROOT`, and `SPEC_REF`. Read its `stack-handoff.json` and log it.

- `stacked` → record merge layers bottom first; the source PR is the terminal aggregate node and keeps its draft state. Never merge or ready it.
- `single-layer` → the PR stays the merge path; no layers.
- `blocked` → log blockers; the PR stays the merge path; continue.
- Toggle wiring pushed to `INTEGRATION_BRANCH` → fetch, `git -C "$WORKTREE_PATH" merge --ff-only REMOTE/INTEGRATION_BRANCH`, verify clean and head = remote. Rerun affected tests through the `testing` skill. Review and Address are not repeated; list toggle commits in *Attention list* for user review.

## Finalize

1. **Refresh.** Check Publication verification and, when stacked, read the chain with the `github` skill Stacks tactic. Head changes invalidate affected evidence; rerun affected tests through the `testing` skill at the final head. Do not rerun Review or Address; list unreviewed commits in *Attention list*. Retain outcomes. Reopen human review only on request. Limits → record stale/incomplete evidence and keep spec open.
2. **Gate closure.** Refresh graph/labels and verify publication. Require read-back completed closure for all in-scope integrated, base-verified, or no-change-verified tasks. Require zero open `hitl` tasks, passing initiative review, current test/review/proof evidence, and verified posts/follow-ups. Pending or failed required checks, unresolved bug/initiative findings, or review/proof blockers keep spec open. Report quality/smell suggestions separately. Follow-up and accepted-risk recommendations do not clear blockers.
3. **Clean up.** Preserve and report dirty, unpushed, blocked, incomplete, or unowned worktrees with exact path, branch, and reason. Otherwise classify per *Integration worktree state*, then *Load and follow the `git` skill to remove the integration worktree, using Worktrees* with `HARNESS_ROOT`, `SOURCE_ROOT`, `RUN_DIR/worktrees/integration.json`, verified pushed `HEAD`, and `--recoverable`; `--discard-ignored` only for confirmed disposable run-owned artifacts after evidence is saved. Verify task worktrees are removed or explicitly preserved. Failed removal keeps spec open. Retain `INTEGRATION_BRANCH`, PR, every layer branch and PR, `WORKTREES_ROOT`, `RUN_DIR`, and `EVIDENCE_ROOT`. Cleanup creates no commits. Changed remote head invalidates closure.
4. **Close.** After all gates and cleanup, recheck head, checks, draft, coverage, and the existing plain spec ref. Preserve PR body. Close spec as completed in its owning tracker with a validation comment naming final commit, branch, PR, and layer PRs bottom first. Read back state, reason, and comment. Partial write → report verified state and blockers, keep spec open, and stop. Never merge or mark ready.

## Attention list

Run after *Finalize*. *Load and follow the `github` skill to inspect review discussion and threads, using Reviews* on the PR and every layer PR. Collect every unresolved thread: threads Address left open for user action, new human threads, and unresolved bug/initiative findings. Add pr-stack toggle commits and other commits pushed after Address as unreviewed items.

Write `tmp/factory-mode-{{featureSlug}}/attention.md`: one table `PR | Thread | Author | Location | Action needed` with clickable thread URLs; action = product or preference decision, missing access/data/authority, unverifiable fix, or other with reason. Then unreviewed commits with links. None → `No review comments require user attention.` Print every thread link and the absolute file path. Never post this list to a PR.

## Output

Spec/PR URLs and draft state, layer PRs bottom first and aggregate, attention list path and links, final pushed/reviewed heads, tests/evidence, automated dispositions and verified follow-ups, synchronization commits/merge result, skipped infrastructure checks, and closure/cleanup outcomes. Name failures, gaps, unfinished tasks, partial writes, and preserved paths.

Last, map every requested spec requirement/task to code, tests, docs, config, and applicable failure/compatibility evidence. Fix gaps or report deferrals.
