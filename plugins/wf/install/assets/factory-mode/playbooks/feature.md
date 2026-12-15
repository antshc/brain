# Feature

Deliver a design through a spec, Swarm, and one reviewed PR, then split it into a stack of safely mergeable draft PRs with the PR as aggregate. Never merge, force-push, or mark ready. After intake, pause only for an explicitly requested checkpoint, human review, or required authority. Decide routine and product choices from Principles and evidence.

Include [Design preferences](../references/execution.md#design-preferences) in every architecture request and Architect runner brief.

## Workflow

At entry, *Load and follow the `show-me-your-work` skill to audit decisions against the transcript.* Load once. Use Log throughout and Report at completion. Retain `tmp/factory-mode-{{featureSlug}}/decisions.tsv` and log forks, defaults, evidence, verdicts, and fixes.

1. **Intake.** Ask once, together, for missing Initiative ID, target branch, and repository (`owner/name`). Require supplied values for all three.
2. **Architect.** *Load and follow the `design` skill to produce a design-only handoff with types, signatures, and module boundaries, using route `architect`.* Pass original requirements, routing inputs, and `caller-auto`. Architect owns grounding. Resolve open questions below. Request one overall `challenge-this` with the design as target per [Challenge this](../references/evidence.md#challenge-this) before handoff or checkpoint; log its Coverage; no findings is not approval. Have Architect resolve findings, challenge new risks, and show absolute artifact paths after review and before any checkpoint. Forward `checkpoint` only when explicitly requested. Architect's spec handoff runs the `design` `spec` route and returns the verified spec ref with the sketch attached.
3. **Swarm.** *Load and follow the `swarm` skill to break a spec into tasks and deliver them with worktree workers as verified commits on one draft PR.* Pass the spec ref and intake inputs. Swarm owns task breakdown (`design` `tasks`, `caller-auto`), the task graph, and the PR. Keep its default `sequential` mode unless parallel was explicitly requested. For `already-satisfied`, require verified base evidence and null PR/pushed head; report evidence and tracker state, skip PR phases and spec closure. For blocked/incomplete, preserve work and report blockers; with a pushed PR continue at Synchronize, else exit to Report.
4. **Synchronize.** Load [Post-implementation](../references/post-implementation.md) and run *Handoff and synchronization*.
5. **Integration tests.** Changed DB, cloud, external API/SDK, broker, filesystem, or network boundaries require their existing integration tests, even with passing unit tests. *Load and follow the `testing` skill to select the minimal DB/cloud integration or service-level component seam and reproduce failures.* Use its commands and Cloud Safety gate. Prefer the fastest setup that exercises the boundary.
6. **Review.** Run *Code review* on the PR: *Load and follow the `review` skill to review code changes and publish findings as PR comments, using route `code`*, then prove the published claims and run any requested human review. This step publishes comments only; it never fixes code.
7. **Address.** Handle the PR comments published in Review. Follow *Address handoff* before *Load and follow the `review` skill to group and investigate PR comments, apply fixes, and reply to every thread, using route `address`.* Respect its rerun gate, waiting states, and product-owner confirmation rules. Fix each issue or close it with a concrete reply. Close what is fixed: after a thread's fix is verified, pushed, and replied to with the fix commit, resolve the thread and read back resolution; this applies to human threads too. Keep open only threads that need user action (product or preference decision, missing access, data, or authority, unverifiable fix); reply with what is missing and the action needed, then leave unresolved and log it for *Attention list*. Blocked handoff → do not bypass it with separate fixes or replies. Apply and log a recommended resolution for every remaining finding in one remediation round only.
8. **PR stack.** Run *PR stack* to split the reviewed PR into safely mergeable stacked draft PRs, adding default-off toggles when needed; the PR becomes the aggregate.
9. **Finalize.** Run *Finalize* for freshness, closure, and cleanup.
10. **Attention list.** Run *Attention list*: save every review comment that requires user attention to `tmp/factory-mode-{{featureSlug}}/attention.md` and print its links.
11. **Report.** Run Report mode with the decision log and transcript. Get cross-model review and print the decision table and Attention section. Save the printed report verbatim to `tmp/factory-mode-{{featureSlug}}/show-me-your-work.md`. Keep it local: never post it to a PR.

## Resolve open questions

For each sketch, Architect, or Challenge this question, retain the original wording, resolve with evidence before accepting the design, and log evidence, reason, rejected alternative, and sketch/rationale changes.

- **Behavior or rationale** → [Evidence](../references/evidence.md#research).
- **Observable uncertainty** → run [Challenge this](../references/evidence.md#challenge-this) with the claim as target: assumption as intent, confirm/refute observations as criteria, cited findings and sketch path as known evidence, scratch path and safety limits as limits, `@outputBase` = `tmp/factory-mode-{{featureSlug}}/challenge-this/`. Challenge this owns execution choice. Testing owns integration-test selection.
- **Design alternatives** → use Design. **Product or preference** → apply the evidence-backed recommendation.
- **Unanswerable** → log `unanswerable` and the concrete access, evidence, or authority gap. Proceed on a safe reversible path.
- **Material risk or revised sketch** → run [Challenge this](../references/evidence.md#challenge-this) with the revised scope and proof artifacts as targets.

## Flow

```text
Flow: Factory-mode Feature

1. Intake → Initiative ID, base branch, repository
2. /design architect (design-only handoff)
   → spec handoff: /design spec caller-auto → spec ref
3. /swarm spec → one draft PR
4. Synchronize handoff
5. /testing integration seams on PR head
6. /review code on the PR
7. /review address on the PR
   → fixed: commit, push, reply, resolve
   → needs user: reply with action, leave open, record
8. /pr-stack PR → stacked layer PRs; PR = aggregate
9. Finalize → freshness, closure, cleanup
10. Save attention.md → print thread links
11. /show-me-your-work Report → save locally (no PR comment)
12. End
```

**Reply:** decision report path, attention list path and every thread link. Include accepted sketch, spec URL, deviations, selected rationale and execution mode, applied recommendations and rejected alternatives, how questions closed and `unanswerable` reasons. Use tables for design alternatives. Include the PR, the stack PRs bottom first with toggles, and Post-implementation output for phases run.
