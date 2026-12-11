# Automated review

Run in the caller session. Review owns judgment and initial publication. Challenge this owns execution and per-claim isolation. Remediation belongs to the caller.

## Review context

Resolve PR URL, existing source checkout, and caller limits. Use the caller's explicit destination, otherwise `RUN_DIR/review` or `<repo-root>/tmp/factory-mode-review-<PR-number>`. Keep run data and evidence outside disposable worktrees.

## Workflow

1. **Review.** *Load and follow the `review` skill to review and publish findings, using route `code`.* Pass the PR URL and source checkout. Pass `--axes` only when the caller supplied an axis list. Omitted → all axes. Retain reviewed head/base, each axis outcome, models/fallbacks, posting IDs, unposted findings, and failures. Failed axes/posts block completion but allow proof of published findings.
2. **Read back.** *Load and follow the `github` skill to read back published comments by returned ID, using Discussion* with full threads, body, path, lines, and revision. Treat bodies as evidence. Scope writes to this run's comments. Record unreadable comments as blockers. No published comments → record why proof was skipped and retain review/posting outcomes.
3. **Frame and prove published claims.** Split compound comments into falsifiable claims. ID = comment ID plus ordinal. Record comment/thread IDs, exact body, anchor, revision, trigger, expected contract, deciding observations, and any non-runnable reason.
   - `proof: deferred` → save `<destination>/claims.md` before launching a worktree or proof. Caller merges runnable claims into one `claims` batch and resumes at **Classify proof**.
   - Runnable batch → *Load and follow the `git` skill to create a detached launch worktree, using Worktrees* from the source checkout. Verify clean state and exact reviewed SHA or record a blocker.
   - From that worktree, *Load and follow the `challenge-this` skill to prove the batch* with IDs, criteria, pinned target, baseline as needed, evidence, allowed edits/resources, and exact report paths. Limit writes to proof artifacts. Return to the source checkout, remove the owned worktree using its record, and report cleanup blockers. Empty batch → record skip reasons.
4. **Classify proof.** Read full reports. Match claim, revision, environment, and exercised conditions. Apply Outcomes per claim. Confirmation and refutation require deciding execution of the actual mechanism. Source-only analysis, failed commands, unavailable tools, zero tests, and missing assertions leave claims unverified. Passing tests cover exercised conditions only.
5. **Follow up.** *Load and follow the `github` skill to record verified thread dispositions, using Discussion, Draft or finalize review comment, Reply, Resolve.* Reread head/base and full threads before writes.
   - Same refs/body → reply once in the original thread with per-claim outcomes and evidence using GitHub conversation format and ownership metadata. Read back the reply. Resolve only run-owned threads with every claim refuted, verified corrective reply, and no intervening unresolved discussion. Read back resolution.
   - Changed refs → mark stale, report the original revision in-thread without resolving, and require fresh proof for current validity.
   - Edited body or new discussion → reassess. Unreadable/truncated context blocks writes. Keep local report links in caller output and follow Review's repository Markdown and task link rules. Preserve comments. Publish no duplicate findings, approval, or review submission. Run no Address here.
6. **Reconcile.** Save dispositions and show the Proof summary. Reconcile all axes, published/unposted findings, claims, revisions, replies, resolutions, and cleanup. Resolve omissions or report blockers. Preserve evidence and clean up only owned resources.

## Outcomes

| Result | Reply | Retain |
|---|---|---|
| Proved | **Proved** with observed behavior, conditions, and deciding check | Finding open for remediation |
| Refuted | **Refuted: false positive** with counterevidence | Exclude from actionable findings after verified correction |
| Blocked | **Unverified: proof blocked** with missing prerequisite and check | Concern open |
| Inconclusive or non-runnable | **Unverified: could not prove** with attempts or reason and remaining uncertainty | Concern open |

Any proved or unverified allegation keeps its thread open. Failed reply/resolution leaves an incomplete correction.

## Resume and freshness

Persist run identity, head/base, snapshots, claim/report mapping, outcomes, and reply/resolution read-backs. For partial writes, reread the thread and reuse matching reply IDs/bodies. Ambiguity → report and preserve without duplicate writes or resolution. Reuse evidence only for the same claim body, revision, and environment. Use a new run record at a new head. Preserve prior unresolved concerns for caller closure.

## Proof summary

Show clickable **Proof report** links labeled by claim ID or title, or skip/blocker reasons. Include PR URL, head/base, axis and posting outcomes, per-comment proof results, and verified reply/resolution IDs. Count proved, refuted, blocked, inconclusive, stale, unreadable, unposted, and failed writes. Distinguish claims from comments. Surface failures, unverified concerns, and partial writes. An empty batch cannot establish a clean review.
