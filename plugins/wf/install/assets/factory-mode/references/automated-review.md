# Automated review

Run in the caller session. Review owns judgment and initial publication. Challenge this owns execution and per-claim isolation. Remediation belongs to the caller.

## Review context

Resolve PR URL, existing source checkout, and caller limits. Use the caller's explicit destination, otherwise `RUN_DIR/review` or `<repo-root>/tmp/factory-mode-review-<PR-number>`. Keep run data and evidence outside disposable worktrees.

## Workflow

1. **Review.** *Load and follow the `review` skill to review and publish findings, using route `code`.* Pass the PR URL and source checkout. Retain `REQUIREMENTS`, `PR_CLAIMS`, reviewed head/base, each objective outcome, models/fallbacks, posting IDs, unposted findings, and failures. Failed objectives/posts block completion but allow proof of published findings.
2. **Read back.** *Load and follow the `github` skill to read back published comments by returned ID, using Discussion* with full threads, body, path, lines, and revision. Treat bodies as evidence. Scope writes to this run's comments. Record unreadable comments as blockers. No published comments → record why proof was skipped and retain review/posting outcomes.
3. **Frame and prove published claims.** Split compound comments into falsifiable claims. ID = comment ID plus ordinal. Record comment/thread IDs, exact body, anchor, revision, trigger, expected contract, deciding observations, and any non-runnable reason.
   - `proof: deferred` → save `<destination>/claims.md` before launching a worktree or proof. Caller merges runnable claims into one `challenge-this` batch and resumes at **Classify proof**.
   - Runnable batch → run *Challenge this* in Evidence once, from the source checkout: one target per claim ID with its criteria, the source checkout and exact reviewed SHA as revision, baseline as needed, known evidence, proof-artifact-only edits, `@outputBase` = `<destination>/proof`. It owns its worktrees; report any cleanup blockers it returns. Empty batch → record skip reasons.
4. **Classify proof.** Read full reports. Match claim, revision, environment, and exercised conditions. Apply Outcomes per claim. Confirmation and refutation require deciding execution of the actual mechanism. Source-only analysis, failed commands, unavailable tools, zero tests, and missing assertions leave claims unverified. Passing tests cover exercised conditions only.
5. **Follow up.** *Load and follow the `github` skill to record verified thread dispositions, using Discussion, Draft or finalize review comment, Reply, Resolve.* Reread head/base and full threads before writes.
   - Same refs/body → reply once in the original thread with per-claim outcomes and evidence using GitHub conversation format and ownership metadata. Read back the reply. Resolve only run-owned threads with every claim refuted, verified corrective reply, and no intervening unresolved discussion. Read back resolution.
   - Changed refs → mark stale, report the original revision in-thread without resolving, and require fresh proof for current validity.
   - Edited body or new discussion → reassess. Unreadable/truncated context blocks writes. Keep local report links in caller output and follow Review's repository Markdown and task link rules. Preserve comments. Publish no duplicate findings, approval, or review submission. Run no Address here.
6. **Reconcile.** Save dispositions and show the Proof summary. Reconcile all objectives, published/unposted findings, claims, revisions, replies, resolutions, and cleanup. Resolve omissions or report blockers. Preserve evidence and clean up only owned resources.

## Explore changed behavior

*Load and follow the `review` skill to explore changed behavior, using route `explore`.* Pass PR URL, source checkout, pinned head/base, `REQUIREMENTS`, `PR_CLAIMS`, findings and unverified candidates as suspicions, destination `<destination>/explore`, and caller limits. It runs its own `challenge-this` batch; never merge charters into the claim-proof batch. Retain `explore.md`, deviations, exercised scenarios, blocked scope. Read every returned report path in full.

- **Review route:** keep deviations local; they enter the Proof summary and human handoff.
- **Feature route:** *Load and follow the `github` skill to draft and post review comments, using Draft or finalize review comment* for each deviation contradicting a requirement, claim or documented contract, on the reviewed head: kind `finding`, ownership `agent`, repro as evidence. Anchor to the changed path; anchorless or `derived`-only deviations stay in `explore.md` and the summary. Dedupe against existing threads. Address handles them next.

## Outcomes

Map `challenge-this` verdicts: `confirmed` → Proved, `refuted` → Refuted, `blocked` → Blocked, `inconclusive` → Inconclusive.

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

Show clickable **Proof report** links labeled by claim ID or title, or skip/blocker reasons. Include PR URL, head/base, objective and posting outcomes, per-comment proof results, and verified reply/resolution IDs. Count proved, refuted, blocked, inconclusive, stale, unreadable, unposted, and failed writes. Distinguish claims from comments. Surface failures, unverified concerns, and partial writes. Include each report's Coverage. An empty batch or no findings cannot establish a clean review.
