# Feature

Deliver a design through Implement's task graph to one reviewed draft PR. Never merge, force-push, or mark ready. After intake, pause only for an explicitly requested checkpoint, human review, or required authority. Decide routine and product choices from Principles and evidence.

Include [Design preferences](../references/execution.md#design-preferences) in every architecture request and Architect runner brief.

## Workflow

At entry, *Load and follow the `show-me-your-work` skill to audit decisions against the transcript.* Load once. Use Log throughout and Report at completion. Retain `tmp/factory-mode-{{featureSlug}}/decisions.tsv` and log forks, defaults, evidence, verdicts, and fixes.

1. **Intake.** Ask once, together, for missing Initiative ID, target branch, and repository (`owner/name`). Require supplied values for all three.
2. **Architect.** *Load and follow the `design` skill to produce a design-only handoff with types, signatures, module boundaries, and an implementation plan, using route `architect`.* Pass original requirements and routing inputs. Architect owns grounding. Resolve open questions below. Request one overall `challenge-this` before handoff or checkpoint. Have Architect resolve findings, challenge new risks, and show absolute artifact paths after review and before any checkpoint. Forward `checkpoint` only when explicitly requested. Continue with the accepted plan and complete design package.
3. **Implement.** *Load and follow the `implement` skill to produce a draft PR through its task graph.* Pass the absolute accepted plan path and intake inputs. Implement owns spec creation and task breakdown. Keep its default mode unless parallel was explicitly requested. For `already-satisfied`, require verified base evidence and null PR/pushed head. Report evidence and tracker state, skip PR phases and spec closure. For blocked/incomplete, preserve work and report blockers. Both exit to Report.
4. **Synchronize.** For a complete `ready` handoff, load [Post-implementation](../references/post-implementation.md) and run *Handoff and synchronization*.
5. **Integration tests.** Changed DB, cloud, external API/SDK, broker, filesystem, or network boundaries require their existing integration tests, even with passing unit tests. *Load and follow the `testing` skill to select the minimal DB/cloud integration or service-level component seam and reproduce failures.* Use its commands and Cloud Safety gate. Prefer the fastest setup that exercises the boundary.
6. **Review.** Run *Code review* through proof and any requested human review.
7. **Address.** *Load and follow the `review` skill to group and investigate PR comments, apply fixes, and reply to every thread, using route `address`.* Fix each issue or close it with a concrete reply. Apply and log a recommended resolution for every remaining finding in one remediation round only.
8. **Finalize.** Run *Finalize* for freshness, closure, and cleanup.
9. **Report.** Run Report mode with the decision log and transcript. Get cross-model review and print the decision table and Attention section.
10. **Publish report.** With a PR, *Load and follow the `github` skill to upsert one top-level comment, using Pull requests, Conversation* containing the full decision table and Attention section with standalone marker `<!-- factory-mode:decision-report -->`. Read back exact text and save the URL. No PR or failed/ambiguous publication → retain the local report and state why. Keep the report, PR body, and decision log separate.

## Resolve open questions

For each sketch, Architect, or Challenge this question, retain the original wording, resolve with evidence before accepting the design, and log evidence, reason, rejected alternative, and sketch/rationale changes.

- **Behavior or rationale** → [Evidence](../references/evidence.md#research).
- **Observable uncertainty** → *Load and follow the `challenge-this` skill to test the claim.* Pass `@question`, `@criteria` (assumption and confirm/refute observations), `@repoFacts` (cited findings and sketch path), and `@limits` (scratch path and safety limits). Read the full report. Challenge this owns execution choice. Testing owns integration-test selection.
- **Design alternatives** → use Design. **Product or preference** → apply the evidence-backed recommendation.
- **Unanswerable** → log `unanswerable` and the concrete access, evidence, or authority gap. Proceed on a safe reversible path.
- **Material risk or revised sketch** → *Load and follow the `challenge-this` skill to seek counterexamples* on the revised scope and proof artifacts.

**Reply:** decision report and verified comment URL or blocker. Include accepted sketch, deviations, selected rationale and execution mode, applied recommendations and rejected alternatives, how questions closed and `unanswerable` reasons. Use tables for design alternatives. Include Post-implementation output for phases run.
