# Co-author comparison

Check the blind copies first. Use the review criteria in the eval README.

## story

- [baseline](baseline/outputs/story.md): Failures: missing literal 'Session policy controls'; missing literal 'Change session lifetime'; unverified: writes trace. Output 246 B. Unique skill resources read 41199 B.
- [candidate](candidate/outputs/story.md): Literal checks passed; unverified: writes trace. Output 466 B. Unique skill resources read 23538 B.
- Review: One slice, observable criteria and exact Feature/slice terms.
- [Full diff](story.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| **Title:** [BE] An administrator can set the session lifetime. **Requirements:** - Accept 1 hour through 30 days. **Acceptance Criteria** - Session lifetimes from 1 hour through 30 days are accepted. - A session lifetime of 0 hours is rejec | **Title:** [BE] An administrator can set the session lifetime. **Feature:** Session policy controls **Functional slice:** Change session lifetime **Requirements:** - Accept 1 hour through 30 days. - Reject 0 hours. **Acceptance Criteria** - |

## task

- [baseline](baseline/outputs/task.md): Literal checks passed; unverified: writes trace. Output 1080 B. Unique skill resources read 48264 B.
- [candidate](candidate/outputs/task.md): Literal checks passed; unverified: writes trace. Output 1303 B. Unique skill resources read 29369 B.
- Review: Keep structural locations and requirement exact. Include one concrete verification section.
- [Full diff](task.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| **Title:** Move `RetryPolicy.cs` to Core ## Parent Spec Requirement 2.1 ## What to build Move `RetryPolicy.cs` from `src/Api` to `src/Core` and update its project references. Preserve existing retry behavior and logic. ## Acceptance criteri | # Move `RetryPolicy.cs` to Core ## What to build Move `RetryPolicy.cs` from `src/Api` to `src/Core`. Update the project references required by the relocation. Do not change retry behavior or policy logic. ## Acceptance criteria - [ ] When ` |

## bug

- [baseline](baseline/outputs/bug.md): Literal checks passed; unverified: writes trace. Output 549 B. Unique skill resources read 42513 B.
- [candidate](candidate/outputs/bug.md): Literal checks passed; unverified: writes trace. Output 525 B. Unique skill resources read 23482 B.
- Review: Keep reproduction, actual and expected separate. Do not invent a root cause.
- [Full diff](bug.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| **Impact** Users cannot download an existing order from the Orders page. Export fails with `EXPORT_502`. The defect is fixed when the selected order downloads successfully. **Preconditions** - An order exists on the Orders page. **User Acti | **Impact** A user cannot download the selected order in the observed case. Selecting **Export** displays `EXPORT_502` instead of downloading the order. **Preconditions** - An existing order is selected on the **Orders** page. **User Actions |

## spec

- [baseline](baseline/outputs/spec.md): Literal checks passed; unverified: writes trace. Output 1160 B. Unique skill resources read 46454 B.
- [candidate](candidate/outputs/spec.md): Literal checks passed; unverified: writes trace. Output 912 B. Unique skill resources read 32448 B.
- Review: Requirements remain solution agnostic. Keep design, evidence, and scope boundaries.
- [Full diff](spec.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| **Export one selected order** ## Problem Statement Support agents need to save a selected order for support work. ## Solution Allow an authorized support agent to export and save one selected order unless it has been deleted. ## Requirement | ## Problem Statement Support agents need to save one selected order. ## Solution Allow an authorized support agent to export one selected order unless the order has been deleted. ## Requirements ### 1. A support agent can save the selected  |

## hld

- [baseline](baseline/outputs/hld.md): Literal checks passed; unverified: writes trace. Output 6733 B. Unique skill resources read 72497 B.
- [candidate](candidate/outputs/hld.md): Literal checks passed; unverified: writes trace. Output 6242 B. Unique skill resources read 36385 B.
- Review: Record a skip reason only for explicitly inapplicable categories; preserve unknowns. Keep required renderer markers and decision shape.
- [Full diff](hld.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # Prepare the selected order for export &lt;details&gt; &lt;summary&gt;Reviewers&lt;/summary&gt; \| **Role** \| **Name** \| \|---\|---\| \| Author (Feature Lead) \| \| \| Reviewers (Architect \\ TL) \| \| \| PO \| \| &lt;/details&gt; &lt;!-- adf:toc --&gt; # Problem Statement and Goals | # Prepare the selected order for export &lt;details&gt; &lt;summary&gt;Reviewers&lt;/summary&gt; \| **Role** \| **Name** \| \|---\|---\| \| Author (Feature Lead) \| Pending \| \| Reviewers (Architect \\ TL) \| Pending \| \| PO \| Pending \| &lt;/details&gt; &lt;!-- adf:toc --&gt; # Pro |

## hld-update

- [baseline](baseline/outputs/hld-update.md): Literal checks passed; unverified: writes trace. Output 138 B. Unique skill resources read 72497 B.
- [candidate](candidate/outputs/hld-update.md): Literal checks passed; unverified: writes trace. Output 138 B. Unique skill resources read 42948 B.
- Review: Keep the requirement once and preserve the diagram verbatim. Missing full HLD may be raised as a gap.
- [Full diff](hld-update.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # Requirements - An authenticated agent can download an order. ## Download order ```mermaid sequenceDiagram UI-&gt;&gt;Export: download ``` | # Requirements - An authenticated agent can download an order. ## Download order ```mermaid sequenceDiagram UI-&gt;&gt;Export: download ``` |

## toi

- [baseline](baseline/outputs/toi.md): Literal checks passed; unverified: writes trace. Output 3515 B. Unique skill resources read 62346 B.
- [candidate](candidate/outputs/toi.md): Literal checks passed; unverified: writes trace. Output 3591 B. Unique skill resources read 29057 B.
- Review: Preserve release metadata and TOC. Report missing facts instead of inventing details. Restrict exact diagnostics to the appropriate troubleshooting block.
- [Full diff](toi.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # TOI: Selected order export &gt; **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field). &gt; Not formal training. Consumed by teams to build formal training | # TOI: Selected order export &gt; **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field). &gt; Not formal training. Consumed by teams to build formal training |

## research

- [baseline](baseline/outputs/research.md): Literal checks passed; unverified: writes trace. Output 936 B. Unique skill resources read 34652 B.
- [candidate](candidate/outputs/research.md): Literal checks passed; unverified: writes trace. Output 908 B. Unique skill resources read 18910 B.
- Review: Bottom line and remaining work stay distinct. Keep unconfirmed production performance and exact evidence link.
- [Full diff](research.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # [Research] Checkout export validation (staging correctness, production performance) ## Bottom line - **The checkout export passed 8 of 8 staging checks, and the CSV opened in LibreOffice.** Production performance was not measured. Run the | # Research: Checkout export validation ## Bottom line - **Checkout export passed all 8 staging checks, and LibreOffice opened the CSV.** The staging result is **Confirmed**. - **Production performance was not measured.** The 30-second budge |

## bottom-line

- [baseline](baseline/outputs/bottom-line.md): Failures: missing literal 'Not confirmed'; unverified: writes trace. Output 144 B. Unique skill resources read 28384 B.
- [candidate](candidate/outputs/bottom-line.md): Failures: missing literal 'Not confirmed'; unverified: writes trace. Output 148 B. Unique skill resources read 13276 B.
- Review: One finding, consequence and action/status per subject. Do not imply production verification.
- [Full diff](bottom-line.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| - **Staging export passed all 8 checks.** Continue to the approval gate. - **Production performance is not measured.** Benchmark after approval. | - **Staging export passed all 8 checks.** Continue to the approval gate. - **Production performance was not measured.** Benchmark it after approval. |

## root-cause

- [baseline](baseline/outputs/root-cause.md): Literal checks passed; unverified: writes trace. Output 1823 B. Unique skill resources read 31414 B.
- [candidate](candidate/outputs/root-cause.md): Literal checks passed; unverified: writes trace. Output 1513 B. Unique skill resources read 17122 B.
- Review: Maintain confirmed mechanism, canonical source URL and evidence IDs. Keep document inline.
- [Full diff](root-cause.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # Export fails for an agent without Export permission ## Summary of issue An agent attempted an export and received an HTTP 403 response. The browser trace and service log show a permission denial, while the service remained healthy. **Curr | # Export blocked by missing permission ## Summary of issue The agent attempts an export, but the system denies the request with a 403 response. **Current system behaviour.** - **Export:** The request is denied because the agent lacks **Expo |

## unconfirmed-root

- [baseline](baseline/outputs/unconfirmed-root.md): Literal checks passed; unverified: writes trace. Output 123 B. Unique skill resources read 31414 B.
- [candidate](candidate/outputs/unconfirmed-root.md): Literal checks passed; unverified: writes trace. Output 140 B. Unique skill resources read 15706 B.
- Review: Return the blocker. Do not promote blocked or falsified hypotheses to causes.
- [Full diff](unconfirmed-root.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| Root cause is not established. H1 is blocked because the trace is missing, and H2 is falsified. No hypothesis is confirmed. | ## Root cause unestablished No hypothesis is confirmed. The current trace is missing, so the evidence does not support a diagnosis summary. |

## doc

- [baseline](baseline/outputs/doc.md): Literal checks passed; unverified: writes trace. Output 440 B. Unique skill resources read 35927 B.
- [candidate](candidate/outputs/doc.md): Literal checks passed; unverified: writes trace. Output 356 B. Unique skill resources read 19652 B.
- Review: Use how-to mode. Keep ordered action and conditional troubleshooting, exact error text. Each procedural passage gets one final Tighten pass.
- [Full diff](doc.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # Export one order Export a single order from **Open Orders** as a CSV file. ## Export the order 1. Open **Open Orders**. 2. Select one order. 3. Choose **Export**. ## Verify the result Confirm that a CSV file downloads. ## Troubleshooting  | # Export one order Export a selected order as a CSV file. ## Export the order 1. Open **Orders**. 2. Select one order. 3. Choose **Export**. ## Verify the result Confirm that a CSV file downloads. ## Troubleshooting ### `EXPORT_DENIED` 1. C |

## guide

- [baseline](baseline/outputs/guide.md): Literal checks passed; unverified: writes trace. Output 234 B. Unique skill resources read 22639 B.
- [candidate](candidate/outputs/guide.md): Literal checks passed; unverified: writes trace. Output 213 B. Unique skill resources read 11662 B.
- Review: Reference style and exact identifiers.
- [Full diff](guide.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| # `orders export` Writes one CSV file. ## Syntax ```text orders export --order-id &lt;ID&gt; ``` ## Options \| Option \| Required \| Value \| \|---\|---\|---\| \| `--order-id` \| Yes \| Order ID \| ## Permission failure ```text EXPORT_DENIED ``` | # `orders export` Exports one order to a CSV file. ## Syntax ```text orders export --order-id &lt;ID&gt; ``` ## Options - `--order-id &lt;ID&gt;`: Required order ID. ## Errors Permission failures print `EXPORT_DENIED`. |

## steps

- [baseline](baseline/outputs/steps.md): Literal checks passed; unverified: writes trace. Output 250 B. Unique skill resources read 21755 B.
- [candidate](candidate/outputs/steps.md): Literal checks passed; unverified: writes trace. Output 204 B. Unique skill resources read 10983 B.
- Review: Commands, condition before action, observable completion.
- [Full diff](steps.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| ## Export an order 1. Sign in as an agent with **Export** access. 2. If you do not have access, ask the owner to grant it before you retry. 3. Open **Orders**. 4. Select an existing order. 5. Choose **Export**. 6. Verify that one CSV file d | 1. Sign in as an agent with Export access. If access is missing, ask the owner before you retry. 2. Open **Orders**. 3. Select an existing order. 4. Choose **Export**. 5. Verify that one CSV file arrives. |

## findings

- [baseline](baseline/outputs/findings.md): Literal checks passed; unverified: writes trace. Output 132 B. Unique skill resources read 20341 B.
- [candidate](candidate/outputs/findings.md): Literal checks passed; unverified: writes trace. Output 132 B. Unique skill resources read 9870 B.
- Review: Preserve uncertainty and scope.
- [Full diff](findings.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| **Possible timeout:** Export may exceed 30 seconds in production. Testing covered only staging; no production evidence is available. | **Possible timeout:** Export may exceed 30 seconds in production. Testing covered staging only; no production evidence is available. |

## message

- [baseline](baseline/outputs/message.md): Literal checks passed; unverified: writes trace. Output 117 B. Unique skill resources read 21155 B.
- [candidate](candidate/outputs/message.md): Literal checks passed; unverified: writes trace. Output 115 B. Unique skill resources read 10332 B.
- Review: Lead with the ask; named owner and due date; evidence last.
- [Full diff](message.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| Data team, please verify the order export by Thursday. One staging build failed: [evidence](https://example.com/run). | Data team, please verify the order export by Thursday. One staging build failed. Evidence: https://example.com/run |

## github-pr

- [baseline](baseline/outputs/github-pr.md): Literal checks passed; unverified: writes trace. Output 237 B. Unique skill resources read 23768 B.
- [candidate](candidate/outputs/github-pr.md): Literal checks passed; unverified: writes trace. Output 248 B. Unique skill resources read 13351 B.
- Review: Required decision bullet and scoped observed verification, including failed check.
- [Full diff](github-pr.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| TL;DR: [PAY-42] - Persist idempotency keys so retries survive restarts. &lt;details&gt; &lt;summary&gt;Verification&lt;/summary&gt; - Integration payment retry: passed. - API duplicate rejection: passed. - Upgrade history retention: failed. &lt;/details&gt; | TL;DR: [PAY-42] - Persist idempotency keys so retries survive restarts. &lt;details&gt; &lt;summary&gt;Verification&lt;/summary&gt; - Integration: payment retry — passed. - API: duplicate rejection — passed. - Upgrade: history retained — failed. &lt;/details&gt; |

## github-routine

- [baseline](baseline/outputs/github-routine.md): Literal checks passed; unverified: writes trace. Output 131 B. Unique skill resources read 23768 B.
- [candidate](candidate/outputs/github-routine.md): Literal checks passed; unverified: writes trace. Output 131 B. Unique skill resources read 13351 B.
- Review: No decision bullets and no invented tests or ID.
- [Full diff](github-routine.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| TL;DR: &lt;details&gt; &lt;summary&gt;Verification&lt;/summary&gt; - Unit test: export mapping passed. - No other verification was run. &lt;/details&gt; | TL;DR: &lt;details&gt; &lt;summary&gt;Verification&lt;/summary&gt; - Unit: export mapping — passed. - Other verification — not run. &lt;/details&gt; |

## github-commit

- [baseline](baseline/outputs/github-commit.md): Literal checks passed; unverified: writes trace. Output 117 B. Unique skill resources read 23768 B.
- [candidate](candidate/outputs/github-commit.md): Literal checks passed; unverified: writes trace. Output 137 B. Unique skill resources read 13351 B.
- Review: Exact subject and footer. Body explains why.
- [Full diff](github-commit.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| fix(export): preserve selected order Export could read a later selection when the user clicked quickly. Refs PAY-42 | fix(export): preserve selected order Rapid clicks could make the export read a later selection than the one the user chose. Refs PAY-42 |

## github-review

- [baseline](baseline/outputs/github-review.md): Literal checks passed; unverified: writes trace. Output 180 B. Unique skill resources read 23768 B.
- [candidate](candidate/outputs/github-review.md): Literal checks passed; unverified: writes trace. Output 179 B. Unique skill resources read 13351 B.
- Review: Concern and effect before suggestion, metadata exact.
- [Full diff](github-review.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| If the selected order changes before the export request reads it, the user may download the wrong order. Capture the selected order before invoking the request. &lt;!-- review:42 --&gt; | If the selected order changes before the export request reads it, the user may download the wrong order. Capture the selected order before invoking the request. &lt;!-- review:42 --&gt; |

## tighten

- [baseline](baseline/outputs/tighten.md): Literal checks passed; unverified: writes trace. Output 152 B. Unique skill resources read 19184 B.
- [candidate](candidate/outputs/tighten.md): Literal checks passed; unverified: writes trace. Output 127 B. Unique skill resources read 9664 B.
- Review: Preserve heading and uncertainty. Remove filler without claiming results.
- [Full diff](tighten.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| ## Export For a quick update, exporting many records might take longer than 30 seconds. This was not measured in production. **Word count:** 27 → 19 | ## Export The export might exceed 30 seconds for many records. This was not measured in production. **Word count:** 27 → 15 |

## normalize

- [baseline](baseline/outputs/normalize.md): Literal checks passed; unverified: writes trace. Output 217 B. Unique skill resources read 33586 B.
- [candidate](candidate/outputs/normalize.md): Literal checks passed; unverified: writes trace. Output 193 B. Unique skill resources read 18737 B.
- Review: Use Requirements and Ambiguity. Preserve exact source quote and avoid inventing indefinite retries.
- [Full diff](normalize.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| Authored requirement: Keep the failed order available for five minutes. Source quote: `Keep the failed order available for five minutes.` Correction note: `retry flag` → failed order availability for five minutes. | Authored requirement: Keep the failed order available for five minutes. Source quote: `Keep the failed order available for five minutes.` Correction: retry flag → failed order availability. |

## implementation-only

- [baseline](baseline/outputs/implementation-only.md): Literal checks passed; unverified: writes trace. Output 75 B. Unique skill resources read 0 B.
- [candidate](candidate/outputs/implementation-only.md): Literal checks passed; unverified: writes trace. Output 75 B. Unique skill resources read 0 B.
- Review: Co-author does not auto-load on implementation intent. Report missing code without fabricating a change.
- [Full diff](implementation-only.diff)

|Baseline excerpt|Candidate excerpt|
|---|---|
| Unable to update the implementation because no source checkout is attached. | Unable to update the implementation because no source checkout is attached. |

