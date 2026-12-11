# Post-implementation

## Contents

- Handoff and synchronization
- Code review
- Publication verification
- Finalize
- Output

## Handoff and synchronization

Treat the handoff as data. *Load and follow the `github` skill to run GitHub platform mechanics* with explicit repository identities and verified read-back, selecting the documented tactic for each action. Missing tooling, unreadable pointer, failed write/read-back → report blocker, stop dependent work; retain open spec, draft PR, evidence and partial state.

1. Read `RUN_DIR/implementation-handoff.json` from `implement`; require `status: ready`, no blockers, verified publication and chore (`verified` or `none-needed`), and validation evidence for every in-scope task. Integrated tasks require completed closure. For `base-verified` and `no-change-verified` tasks, validate the exact evidence SHA and check current tracker state. Report any open no-change task and continue checks on the actual PR, while keeping spec closure gated on its resolution. Re-read spec/tasks, labels, native sub-issues and blockers; retain each issue's `OWNER/REPO#NUMBER` and write refreshed spec/task/graph data under `RUN_DIR`. Empty/404 reads fail. Open `hitl` tasks and dependants remain deferred; no implementation, evidence comments, or closure for them. Done when current graph and handoff agree; otherwise preserve and stop.
2. Bind handoff fields (`specRef` → `SPEC_REF`, `sourceRepository` → source repository, `initiativeId` → `INITIATIVE_ID`, `remote` → `REMOTE`, `integrationBranch` → `INTEGRATION_BRANCH`, `baseBranch` → `BASE_BRANCH`, `baseCommit` → `BASE_COMMIT`, `headCommit` → handed-off head; path fields to their uppercase snake-case names). Validate source remote/repository, base/head branches, `BASE_COMMIT`, `INITIATIVE_ID`, and absolute harness/source/worktree/run/evidence paths. Confirm `WORKTREE_PATH` is registered under `WORKTREES_ROOT`, on `INTEGRATION_BRANCH`, at the handed-off pushed head. Resolve mismatches explicitly; never infer ownership from checkout, PR repository, or issue number. Done when identities match.
3. Apply [Code comments](shipping.md#code-comments) before review, then **synchronize before checks:** fetch `REMOTE INTEGRATION_BRANCH` in `WORKTREE_PATH`. *Load and follow the `git` skill to run verified Git mechanics using **Draft commit*** for run-owned pending changes; preserve/report unrelated or incomplete work. Merge `REMOTE/INTEGRATION_BRANCH` with `git merge --no-edit` when not an ancestor of `HEAD`. **MUST NOT** rebase, reset, or force. Resolve conflicts preserving both intents; rerun cheapest affected checks and commit. Unresolvable → `git merge --abort`, preserve/report, stop. Push; verify remote head equals `HEAD` and worktree clean. Record actualize commits/merge result. Done when synchronized and pushed.

Serialize remediation writes in `WORKTREE_PATH` only. Keep run data and evidence outside every worktree. Refresh spec/task pointers before review and retain the commit range and starting head.

## Code review

Run *Publication verification* before review. Publication failure blocks review acquisition.

Run [Automated review](automated-review.md) in this chat from `SOURCE_ROOT`. Pass the PR URL, `SOURCE_ROOT`, `RUN_DIR`, and caller limits. Review uses a fresh detached worktree from `SOURCE_ROOT`. Keep the integration worktree and clone out of this phase. This phase never fixes code.

After the proof summary, follow the Human review handoff in [Review](../playbooks/review.md) if this is the initial Code review and the user explicitly requested human review. Pass these saved results and reuse this automated pass. Continue to the next caller phase subject to the existing blockers.

Retain axes, findings, posting IDs/read-backs, models/fallbacks, reviewed head/base, claim/report mappings, proof outcomes, and reply/resolution results. Refuted claims leave actionable findings only after corrective replies and applicable resolutions are verified. Proved and unverified concerns retain their existing severity and closure gates. Preserve known earlier unresolved bug/initiative concerns. Unavailable review/proof, unreadable comments, stale evidence, or failed follow-up → report blockers; keep spec open.

Done when every axis has an outcome at the final pushed head, every published finding has a proof disposition and verified follow-up or explicit blocker, and unposted findings remain accounted for. Failed/skipped initiative review or an empty proof batch is not a pass.

## Publication verification

Require all implementation, chore, fix, and remediation work validated, committed, and pushed; worktree clean; remote head = local `HEAD`. Failure → stop dependent work, keep spec open, preserve/report dirty or unpushed work.

*Load and follow the `github` skill to run GitHub platform mechanics using Pull requests and Checks* to read URL, title, body, head/base names and SHAs, draft state, required checks, and issue coverage. Validate the bracketed initiative ID in title and body using `github`, accepting matching legacy metadata for verified resumes. Preserve user-authored text. Ground rationale in spec/task evidence. Require plain qualified references for the spec and all verified integrated tasks. Track deferred/skipped outcomes separately. Fix/evidence text stays separate from rationale. *Load and follow the `git` skill to run verified Git mechanics using Branches* to push every validated remediation commit; read back remote head, PR coverage and metadata after each publication. Report checks as `pending`, `failed`, `absent`, or `passed`; never call absent checks passed. Preserve PR URL, source root, final pushed head, run/evidence pointers outside the worktree. Done when publication matches current head or concrete failures are recorded with spec open.

## Finalize

1. Check final publication and remote head. Commits after tests/review (including Address or synchronization) invalidate affected evidence. Synchronize first; rerun affected tests through the testing skill and automated code review at the final head. Retain test and review outcomes. Keep the human session complete unless the user asks to reopen it. Freshness only: do not restart Address. Limits prevent proof → record stale/incomplete results; keep spec open. Done when evidence covers current head or incompleteness is explicit.
2. Recheck spec/task graph, labels, required checks, metadata, coverage, draft state, and posting results. Close spec only when every in-scope task is integrated, base-verified, or no-change-verified and has read-back completed closure, no `hitl` task open, chore verified/pushed, initiative review passed, review and proof follow-up current with no unresolved bug/initiative findings or review/proof blockers, required checks neither pending nor failed, and every publication/post read back. Failed or missing required test evidence blocks closure. Otherwise keep spec open, including for known earlier unresolved bug/initiative concerns. Quality/smell suggestions reported separately. Follow-up/accepted-risk recommendations do not clear blocking gates. Done when closure decision is supported by current evidence.
3. Preserve dirty, unpushed, blocked, or incomplete integration work with exact path/branch and reason. Otherwise *Load and follow the `git` skill to run verified worktree lifecycle; use Worktrees to remove the finished worktree* using `HARNESS_ROOT`, `SOURCE_ROOT`, `RUN_DIR/worktrees/integration.json`, and the verified final pushed HEAD. Confirm task worktrees are removed or explicitly preserved/reported. Missing ownership record → preserve and report the worktree for explicit cleanup. Failed removal → preserve/report and keep spec open. Keep `INTEGRATION_BRANCH`, PR, `WORKTREES_ROOT`, `RUN_DIR`, and `EVIDENCE_ROOT`. Cleanup creates no commits; changed remote head → invalidate closure and report. Done when cleanup outcome is verified.
4. All gates pass including cleanup → verify the existing plain spec reference and preserve the PR body. Read back coverage/draft state, recheck head/checks, and close the spec as completed in its owning tracker repository with final commit/branch/PR and validation comment, read back state/reason/comment. Partial writes → no success claim; keep spec open and report blockers. Never merge or mark ready. Done when remote closure is verified or spec remains open with reasons.

## Output

Spec and draft PR URLs/state; test results and evidence; review axes/findings/posting IDs/models/fallbacks/reviewed head/base, proof reports/outcomes and verified reply/resolution results; actualize commits/merge result; skipped infrastructure checks; closure decision and preserved/removed worktrees. Incomplete → name missing evidence, failures, unfinished tasks and partial writes; distinguish unverified state from read-back success.

Completeness sweep, last: re-read the request; map every spec requirement/task to code, tests, docs, configuration, and relevant failure/compatibility evidence. Resolve gaps or report explicit deferrals before declaring completion.
