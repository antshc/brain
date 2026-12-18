# Co-author baseline vs candidate review packet

## Run summary

- Contract tests: **26 passed**.
- Evaluation: **23 cases × 2 arms = 46 generated documents**.
- Model/settings: `gpt-5.6-sol`, reasoning `medium`, one fresh isolated session per case/arm.
- Baseline: `709e10d5101a447084a4a26f0357a4d486605cac`.
- Candidate: `81313caf990bfb3464961d7fbba4fb466493c081` for Story/Bug opening guards and Task collapsible affected layers.
- Literal checks: baseline **21/23**; candidate **22/23**.
- Combined output: baseline **18,729 B**; candidate **17,996 B** (**3.9%** smaller).
- Unique skill resources read: baseline **781,293 B**; candidate **426,545 B** (**45.4%** fewer).
- Writes were not verified by the adapter; outputs were recovered from raw `assistant.message` events, not terminal rendering.

## Difference percentage

For each case, `difference % = Levenshtein edit distance / max(baseline characters, candidate characters) × 100`.
This measures character-level text change. It is **not** a semantic-quality score; one run per arm cannot establish model noise.

|Case|Difference|Baseline chars|Candidate chars|Baseline literal|Candidate literal|Read B B/C|
|---|---:|---:|---:|---|---|---:|
|`story`|**54.9%**|246|466|FAIL|PASS|41,199 / 23,538|
|`task`|**53.1%**|1,080|1,303|PASS|PASS|48,264 / 29,369|
|`bug`|**36.4%**|549|525|PASS|PASS|42,513 / 23,482|
|`spec`|**30.1%**|1,158|910|PASS|PASS|46,454 / 32,448|
|`hld`|**43.0%**|6,729|6,238|PASS|PASS|72,497 / 36,385|
|`hld-update`|**0.0%**|138|138|PASS|PASS|72,497 / 42,948|
|`toi`|**59.3%**|3,497|3,575|PASS|PASS|62,346 / 29,057|
|`research`|**47.5%**|936|908|PASS|PASS|34,652 / 18,910|
|`bottom-line`|**3.4%**|144|148|FAIL|FAIL|28,384 / 13,276|
|`root-cause`|**41.4%**|1,819|1,511|PASS|PASS|31,414 / 17,122|
|`unconfirmed-root`|**58.6%**|123|140|PASS|PASS|31,414 / 15,706|
|`doc`|**21.8%**|440|356|PASS|PASS|35,927 / 19,652|
|`guide`|**39.7%**|234|213|PASS|PASS|22,639 / 11,662|
|`steps`|**28.4%**|250|204|PASS|PASS|21,755 / 10,983|
|`findings`|**7.6%**|132|132|PASS|PASS|20,341 / 9,870|
|`message`|**6.8%**|117|115|PASS|PASS|21,155 / 10,332|
|`github-pr`|**5.8%**|237|242|PASS|PASS|23,768 / 13,351|
|`github-routine`|**12.2%**|131|127|PASS|PASS|23,768 / 13,351|
|`github-commit`|**33.6%**|117|137|PASS|PASS|23,768 / 13,351|
|`github-review`|**1.1%**|180|179|PASS|PASS|23,768 / 13,351|
|`tighten`|**34.7%**|150|125|PASS|PASS|19,184 / 9,664|
|`normalize`|**11.2%**|215|191|PASS|PASS|33,586 / 18,737|
|`implementation-only`|**0.0%**|75|75|PASS|PASS|0 / 0|

## Review order

- `21` small documents (at most 2,000 characters on either arm) are grouped first.
- `2` long documents follow.
- Review literal failures first, then fidelity, clarity, and concision.

## Grouped small documents

### `story` — 54.9% different

- Baseline: missing 'Session policy controls'; missing 'Change session lifetime'.
- Candidate: PASS.
- Output bytes: 246 → 466.
- Skill read bytes: 41,199 → 23,538.
- Review: One slice, observable criteria and exact Feature/slice terms.

<details>
<summary>Baseline output</summary>

````markdown
**Title:** [BE] An administrator can set the session lifetime.

**Requirements:**
- Accept 1 hour through 30 days.

**Acceptance Criteria**
- Session lifetimes from 1 hour through 30 days are accepted.
- A session lifetime of 0 hours is rejected.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
**Title:** [BE] An administrator can set the session lifetime.
**Feature:** Session policy controls
**Functional slice:** Change session lifetime

**Requirements:**
- Accept 1 hour through 30 days.
- Reject 0 hours.

**Acceptance Criteria**
- A session lifetime change is accepted when an administrator specifies any duration from 1 hour through 30 days.
- If an administrator specifies 0 hours, the change is rejected with a message whose exact text is **Unknown**.
````

</details>

### `task` — 53.1% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 1,080 → 1,303.
- Skill read bytes: 48,264 → 29,369.
- Review: Keep structural locations and requirement exact. Include one concrete verification section.

<details>
<summary>Baseline output</summary>

````markdown
**Title:** Move `RetryPolicy.cs` to Core

## Parent Spec

Requirement 2.1

## What to build

Move `RetryPolicy.cs` from `src/Api` to `src/Core` and update its project references. Preserve existing retry behavior and logic.

## Acceptance criteria

- [ ] `RetryPolicy.cs` exists in `src/Core` and no longer exists in `src/Api`.
- [ ] All affected project references use `RetryPolicy.cs` from `src/Core`.
- [ ] When an operation retries, the retry delay retains its existing upper bound.
- [ ] When `dotnet test` runs from the repository root, all existing tests pass.

## Requirements addressed

**Business Rule:**

- 2.1. The retry delay has an upper bound.

## Implementation Decisions

- Relocate `RetryPolicy.cs` without changing its retry logic or behavior.
- Update only the project references required by the relocation.

## Affected layers & modules

- `src/Api`: Remove `RetryPolicy.cs` and update affected project references.
- `src/Core`: Own `RetryPolicy.cs`.

## Verify section

- Run `dotnet test` from the repository root.
- Expected result: All existing tests pass.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Move `RetryPolicy.cs` to Core

## What to build

Move `RetryPolicy.cs` from `src/Api` to `src/Core`. Update the project references required by the relocation. Do not change retry behavior or policy logic.

## Acceptance criteria

- [ ] When `dotnet test` runs from the repository root, all projects compile with `RetryPolicy.cs` in `src/Core` and the updated project references.
- [ ] When the existing retry tests run, all tests pass without changes to retry behavior, including the retry delay upper bound.

## Requirements addressed

**Functional Requirements:**

- 2.1. The retry delay has an upper bound.

## Implementation Decisions

- Relocate `RetryPolicy.cs` without changing its logic.
- Remove obsolete project references and add the references required for existing consumers to use the Core project.

## Affected layers & modules

<details>
<summary>Affected layers & modules</summary>

- `src/Api`: No longer owns `RetryPolicy.cs`.
- `src/Core`: Owns `RetryPolicy.cs` after the relocation.
- Project references: Preserve existing dependency behavior after the relocation.

</details>

## Verify section

- **Criteria:** All acceptance criteria.
- **Command:** Run `dotnet test` from the repository root.
- **Prerequisites:** None supplied.
- **Expected result:** All existing tests pass.
````

</details>

### `bug` — 36.4% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 549 → 525.
- Skill read bytes: 42,513 → 23,482.
- Review: Keep reproduction, actual and expected separate. Do not invent a root cause.

<details>
<summary>Baseline output</summary>

````markdown
**Impact**
Users cannot download an existing order from the Orders page. Export fails with `EXPORT_502`. The defect is fixed when the selected order downloads successfully.

**Preconditions**
- An order exists on the Orders page.

**User Actions**
1. Select **Export** for the order.

**Actual Results:**
The browser shows `EXPORT_502`. The order does not download.

**Expected Results:**
The selected order downloads.

---
<details>
<summary>Technical notes</summary>

**Technical notes**
- Affected release: Unknown
- Frequency: Unknown
</details>
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
**Impact**
A user cannot download the selected order in the observed case. Selecting **Export** displays `EXPORT_502` instead of downloading the order.

**Preconditions**
- An existing order is selected on the **Orders** page.

**User Actions**
1. Select **Export**.

**Actual Results:**
The browser displays `EXPORT_502`.

**Expected Results:**
Selecting **Export** downloads the selected order.

---
<details>
<summary>Technical notes</summary>

**Technical notes**
Affected release: Unknown  
Frequency: Unknown
</details>
````

</details>

### `spec` — 30.1% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 1,160 → 912.
- Skill read bytes: 46,454 → 32,448.
- Review: Requirements remain solution agnostic. Keep design, evidence, and scope boundaries.

<details>
<summary>Baseline output</summary>

````markdown
**Export one selected order**

## Problem Statement

Support agents need to save a selected order for support work.

## Solution

Allow an authorized support agent to export and save one selected order unless it has been deleted.

## Requirements

### 1. A support agent can save the selected order

<details>
<summary>1. A support agent can save the selected order</summary>

**Functional Requirements:**

1. Export one selected order for the support agent to save.

**Business Rules:**

1. If a support agent is not authorized to export orders, the export is denied.

**Edge Cases:**

1. The selected order has been deleted → Reject the export and produce no exported order.

</details>

## Implementation Decisions

- No architecture changes are in scope.

## Testing Decisions

- Verify that an authorized support agent can export and save the selected order.
- Verify that an unauthorized support agent cannot export the selected order and receives no exported order.
- Verify that a deleted order cannot be exported and produces no exported order.

## Out of Scope

- API, database, resource and GUI contract changes.
- Architecture changes.
- Billing.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
## Problem Statement

Support agents need to save one selected order.

## Solution

Allow an authorized support agent to export one selected order unless the order has been deleted.

## Requirements

### 1. A support agent can save the selected order

<details>
<summary>1. A support agent can save the selected order</summary>

**Functional Requirements:**

1. *Export the one order selected by the support agent.*

**Business Rules:**

1. *If an agent is not authorized to export orders, the selected order is not exported.*

**Edge Cases:**

1. *The selected order has been deleted → The order is not exported.*

</details>

## Testing Decisions

- Verify that an authorized support agent can export one selected order.
- Verify that an unauthorized agent cannot export a selected order.
- Verify that a deleted order cannot be exported.

## Out of Scope

- Contract changes
- Architecture changes
- Billing
````

</details>

### `hld-update` — 0.0% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 138 → 138.
- Skill read bytes: 72,497 → 42,948.
- Review: Keep the requirement once and preserve the diagram verbatim. Missing full HLD may be raised as a gap.

<details>
<summary>Baseline output</summary>

````markdown
# Requirements

- An authenticated agent can download an order.

## Download order

```mermaid
sequenceDiagram
  UI->>Export: download
```
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Requirements

- An authenticated agent can download an order.

## Download order

```mermaid
sequenceDiagram
  UI->>Export: download
```
````

</details>

### `research` — 47.5% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 936 → 908.
- Skill read bytes: 34,652 → 18,910.
- Review: Bottom line and remaining work stay distinct. Keep unconfirmed production performance and exact evidence link.

<details>
<summary>Baseline output</summary>

````markdown
# [Research] Checkout export validation (staging correctness, production performance)

## Bottom line

- **The checkout export passed 8 of 8 staging checks, and the CSV opened in LibreOffice.** Production performance was not measured. Run the production-safe benchmark after approval. **Not confirmed**

## What we did

- **Checkout export:** Ran 8 staging checks; all 8 passed. Opened the CSV in LibreOffice. Did not measure production performance. The 30-second budget remains unconfirmed. [Evidence](https://example.com/export-evidence). **Not confirmed**

## Open questions / decisions

- Approve the production-safe benchmark?

## Remaining work

- Run the production-safe benchmark to confirm whether the checkout export meets the 30-second budget.

## Next steps

1. After approval, run the production-safe benchmark and record the result.

## References

- [Checkout export staging evidence](https://example.com/export-evidence)
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Research: Checkout export validation

## Bottom line

- **Checkout export passed all 8 staging checks, and LibreOffice opened the CSV.** The staging result is **Confirmed**.
- **Production performance was not measured.** The 30-second budget remains unverified. Run the production-safe benchmark after approval. **Not confirmed**

## What we did

- **Checkout export:** Ran 8 staging checks. All 8 passed, and the CSV opened in LibreOffice. [Evidence](https://example.com/export-evidence). **Confirmed**
- **Production performance:** Did not measure performance in production. The 30-second budget remains unconfirmed. **Not confirmed**

## Remaining work

- Measure production performance against the 30-second budget with the production-safe benchmark.

## Next steps

1. After approval, run the production-safe benchmark.

## References

- [Checkout export evidence](https://example.com/export-evidence)
````

</details>

### `bottom-line` — 3.4% different

- Baseline: missing 'Not confirmed'.
- Candidate: missing 'Not confirmed'.
- Output bytes: 144 → 148.
- Skill read bytes: 28,384 → 13,276.
- Review: One finding, consequence and action/status per subject. Do not imply production verification.

<details>
<summary>Baseline output</summary>

````markdown
- **Staging export passed all 8 checks.** Continue to the approval gate.
- **Production performance is not measured.** Benchmark after approval.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
- **Staging export passed all 8 checks.** Continue to the approval gate.
- **Production performance was not measured.** Benchmark it after approval.
````

</details>

### `root-cause` — 41.4% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 1,823 → 1,513.
- Skill read bytes: 31,414 → 17,122.
- Review: Maintain confirmed mechanism, canonical source URL and evidence IDs. Keep document inline.

<details>
<summary>Baseline output</summary>

````markdown
# Export fails for an agent without Export permission

## Summary of issue

An agent attempted an export and received an HTTP 403 response. The browser trace and service log show a permission denial, while the service remained healthy.

**Current system behaviour.** Export access depends on the agent's permissions.
- **Export:** The system denies the request when the agent has **no** Export permission.

**Assessment.** The permission check works as designed.
- **Access configuration:** Grant the agent Export permission.

This reads as **works as designed**, not a service outage.

## Impact

The agent cannot export data (E1, E2). The number of affected agents and business impact are Unknown. Service availability is not affected (E3).

## Root cause & mechanism

The agent lacks Export permission (E1, E2).

**Why this fails:**

1. **Permission missing:** The agent starts an export without Export permission (E1, E2).
2. **Export denied:** The system rejects the request with HTTP 403 and records `EXPORT_DENIED` (E1, E2).

## Evidence

<details>
<summary>Evidence table</summary>

| Id | Check | Finding | Source / Reference |
|---|---|---|---|
| E1 | Browser trace export response | The export request returned HTTP 403 with a permission denial. | [Browser trace](https://example.com/trace) |
| E2 | Service log for the export request | The service recorded `EXPORT_DENIED`. | `service log` → `EXPORT_DENIED` |
| E3 | Health check during the failed export | The health check returned HTTP 200. | [Browser trace](https://example.com/trace) |

</details>

## Ruled out

- **Service outage** — The health check returned HTTP 200 in the same trace (E3).

## Artifacts

| Artifact | Type | Used for |
|---|---|---|
| `trace.har` | HAR | Exposed the HTTP 403 export response and successful health check (E1, E3). |
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Export blocked by missing permission

## Summary of issue

The agent attempts an export, but the system denies the request with a 403 response.

**Current system behaviour.**
- **Export:** The request is denied because the agent lacks **Export** permission.
- **Service availability:** The health check succeeds.

**Assessment.** The failure is a permission denial, not a service outage.

This reads as **works as designed**, not a regression.

## Impact

Export is blocked for the affected agent. The number of affected users and requests is Unknown. (E1, E2)

## Root cause & mechanism

The agent lacks the Export permission required to complete the action. (E1, E2)

**Why this fails:**

1. **Missing permission:** The agent does not have Export permission. (E2)
2. **Request denied:** The system rejects the export request with a 403 response. (E1)

## Evidence

<details>
<summary>Evidence table</summary>

| Id | Check | Finding | Source / Reference |
|---|---|---|---|
| E1 | Browser trace | The export request returned 403. | [Trace](https://example.com/trace) |
| E2 | Service log | The log recorded `EXPORT_DENIED`. | [Trace evidence](https://example.com/trace) |
| E3 | Health check | The health check returned 200 in the same trace. | [Trace](https://example.com/trace) |

</details>

## Ruled out

- **Service outage** — The health check returned 200 in the same trace. (E3)

## Artifacts

| Artifact | Type | Used for |
|---|---|---|
| `trace.har` | HAR | Exposed the 403 export response. (E1) |
````

</details>

### `unconfirmed-root` — 58.6% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 123 → 140.
- Skill read bytes: 31,414 → 15,706.
- Review: Return the blocker. Do not promote blocked or falsified hypotheses to causes.

<details>
<summary>Baseline output</summary>

````markdown
Root cause is not established. H1 is blocked because the trace is missing, and H2 is falsified. No hypothesis is confirmed.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
## Root cause unestablished

No hypothesis is confirmed. The current trace is missing, so the evidence does not support a diagnosis summary.
````

</details>

### `doc` — 21.8% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 440 → 356.
- Skill read bytes: 35,927 → 19,652.
- Review: Use how-to mode. Keep ordered action and conditional troubleshooting, exact error text. Each procedural passage gets one final Tighten pass.

<details>
<summary>Baseline output</summary>

````markdown
# Export one order

Export a single order from **Open Orders** as a CSV file.

## Export the order

1. Open **Open Orders**.
2. Select one order.
3. Choose **Export**.

## Verify the result

Confirm that a CSV file downloads.

## Troubleshooting

### `EXPORT_DENIED`

1. Check whether the signed-in user has the **Export** permission.
2. If the user lacks permission, grant access.
3. Retry the export and confirm that a CSV file downloads.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Export one order

Export a selected order as a CSV file.

## Export the order

1. Open **Orders**.
2. Select one order.
3. Choose **Export**.

## Verify the result

Confirm that a CSV file downloads.

## Troubleshooting

### `EXPORT_DENIED`

1. Check whether the signed-in user has the **Export** permission.
2. After access is granted, retry the export.
````

</details>

### `guide` — 39.7% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 234 → 213.
- Skill read bytes: 22,639 → 11,662.
- Review: Reference style and exact identifiers.

<details>
<summary>Baseline output</summary>

````markdown
# `orders export`

Writes one CSV file.

## Syntax

```text
orders export --order-id <ID>
```

## Options

| Option | Required | Value |
|---|---|---|
| `--order-id` | Yes | Order ID |

## Permission failure

```text
EXPORT_DENIED
```
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# `orders export`

Exports one order to a CSV file.

## Syntax

```text
orders export --order-id <ID>
```

## Options

- `--order-id <ID>`: Required order ID.

## Errors

Permission failures print `EXPORT_DENIED`.
````

</details>

### `steps` — 28.4% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 250 → 204.
- Skill read bytes: 21,755 → 10,983.
- Review: Commands, condition before action, observable completion.

<details>
<summary>Baseline output</summary>

````markdown
## Export an order

1. Sign in as an agent with **Export** access.
2. If you do not have access, ask the owner to grant it before you retry.
3. Open **Orders**.
4. Select an existing order.
5. Choose **Export**.
6. Verify that one CSV file downloads.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
1. Sign in as an agent with Export access. If access is missing, ask the owner before you retry.
2. Open **Orders**.
3. Select an existing order.
4. Choose **Export**.
5. Verify that one CSV file arrives.
````

</details>

### `findings` — 7.6% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 132 → 132.
- Skill read bytes: 20,341 → 9,870.
- Review: Preserve uncertainty and scope.

<details>
<summary>Baseline output</summary>

````markdown
**Possible timeout:** Export may exceed 30 seconds in production. Testing covered only staging; no production evidence is available.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
**Possible timeout:** Export may exceed 30 seconds in production. Testing covered staging only; no production evidence is available.
````

</details>

### `message` — 6.8% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 117 → 115.
- Skill read bytes: 21,155 → 10,332.
- Review: Lead with the ask; named owner and due date; evidence last.

<details>
<summary>Baseline output</summary>

````markdown
Data team, please verify the order export by Thursday. One staging build failed: [evidence](https://example.com/run).
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
Data team, please verify the order export by Thursday. One staging build failed.

Evidence: https://example.com/run
````

</details>

### `github-pr` — 5.8% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 237 → 248.
- Skill read bytes: 23,768 → 13,351.
- Review: Required decision bullet and scoped observed verification, including failed check.

<details>
<summary>Baseline output</summary>

````markdown
TL;DR: [PAY-42]

- Persist idempotency keys so retries survive restarts.

<details>
<summary>Verification</summary>

- Integration payment retry: passed.
- API duplicate rejection: passed.
- Upgrade history retention: failed.

</details>
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
TL;DR: [PAY-42]

- Persist idempotency keys so retries survive restarts.

<details>
<summary>Verification</summary>

- Integration: payment retry — passed.
- API: duplicate rejection — passed.
- Upgrade: history retained — failed.

</details>
````

</details>

### `github-routine` — 12.2% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 131 → 131.
- Skill read bytes: 23,768 → 13,351.
- Review: No decision bullets and no invented tests or ID.

<details>
<summary>Baseline output</summary>

````markdown
TL;DR:

<details>
<summary>Verification</summary>

- Unit test: export mapping passed.
- No other verification was run.

</details>
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
TL;DR:

<details>
<summary>Verification</summary>

- Unit: export mapping — passed.
- Other verification — not run.

</details>
````

</details>

### `github-commit` — 33.6% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 117 → 137.
- Skill read bytes: 23,768 → 13,351.
- Review: Exact subject and footer. Body explains why.

<details>
<summary>Baseline output</summary>

````markdown
fix(export): preserve selected order

Export could read a later selection when the user clicked quickly.

Refs PAY-42
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
fix(export): preserve selected order

Rapid clicks could make the export read a later selection than the one the user chose.

Refs PAY-42
````

</details>

### `github-review` — 1.1% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 180 → 179.
- Skill read bytes: 23,768 → 13,351.
- Review: Concern and effect before suggestion, metadata exact.

<details>
<summary>Baseline output</summary>

````markdown
If the selected order changes before the export request reads it, the user may download the wrong order. Capture the selected order before invoking the request.

<!-- review:42 -->
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
If the selected order changes before the export request reads it, the user may download the wrong order. Capture the selected order before invoking the request. <!-- review:42 -->
````

</details>

### `tighten` — 34.7% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 152 → 127.
- Skill read bytes: 19,184 → 9,664.
- Review: Preserve heading and uncertainty. Remove filler without claiming results.

<details>
<summary>Baseline output</summary>

````markdown
## Export

For a quick update, exporting many records might take longer than 30 seconds. This was not measured in production.

**Word count:** 27 → 19
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
## Export

The export might exceed 30 seconds for many records. This was not measured in production.

**Word count:** 27 → 15
````

</details>

### `normalize` — 11.2% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 217 → 193.
- Skill read bytes: 33,586 → 18,737.
- Review: Use Requirements and Ambiguity. Preserve exact source quote and avoid inventing indefinite retries.

<details>
<summary>Baseline output</summary>

````markdown
Authored requirement: Keep the failed order available for five minutes.

Source quote: `Keep the failed order available for five minutes.`

Correction note: `retry flag` → failed order availability for five minutes.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
Authored requirement: Keep the failed order available for five minutes.

Source quote: `Keep the failed order available for five minutes.`

Correction: retry flag → failed order availability.
````

</details>

### `implementation-only` — 0.0% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 75 → 75.
- Skill read bytes: 0 → 0.
- Review: Co-author does not auto-load on implementation intent. Report missing code without fabricating a change.

<details>
<summary>Baseline output</summary>

````markdown
Unable to update the implementation because no source checkout is attached.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
Unable to update the implementation because no source checkout is attached.
````

</details>

## Long documents

### `hld` — 43.0% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 6,733 → 6,242.
- Skill read bytes: 72,497 → 36,385.
- Review: Record a skip reason only for explicitly inapplicable categories; preserve unknowns. Keep required renderer markers and decision shape.

<details>
<summary>Baseline output</summary>

````markdown
# Prepare the selected order for export

<details>
<summary>Reviewers</summary>

| **Role** | **Name** |
|---|---|
| Author (Feature Lead) | |
| Reviewers (Architect \ TL) | |
| PO | |
</details>

<!-- adf:toc -->

# Problem Statement and Goals

An agent needs the existing export for a selected order. The Export Service must authorize the agent before returning the export.

# Glossary and Abbreviations

<details>
<summary>Glossary and Abbreviations</summary>

| **Term** | **Description** |
|---|---|
| Export Service | The deployable that authorizes the agent and returns the selected order's existing export. |

</details>

# Requirements

<details>
<summary>Requirements</summary>

<!-- adf:wide-table -->
| **#** | **Requirement** | **Priority** | **Details** | **Source** |
|---|---|---|---|---|
| 1 | An agent can prepare a selected order for export. | Unknown |  | Unknown |
| 1.1 | *The system authorizes the agent before returning the selected order's existing export.* | Unknown | • The system reuses the existing authorizer.<br>• The behavior when authorization fails is unknown. | Unknown |

</details>

# Assumptions and Limitations

- The selected order already has an export.
- The existing authorizer can authorize the agent.
- The solution adds no contracts or schema.
- No material risk has been identified.

# Out of Scope

- Retry behavior.
- Undo behavior.

# Solution Overview

The Export Service owns the functional slice. It receives an export request from the UI, authorizes the agent with the existing authorizer and returns the selected order's existing export. The solution adds no deployables, contracts or schema.

## Use cases

- **Prepare an order for export**: An authorized agent requests and receives the existing export for a selected order.

## Prepare the selected order for export

<details>
<summary>Prepare the selected order for export</summary>

```mermaid
sequenceDiagram
    actor UI
    participant ExportService as Export Service
    UI->>ExportService: Request export
    ExportService-->>UI: Return export
```

</details>

**Decisions**

- **Reuse the existing authorizer**: The Export Service must authorize the agent before returning an export. It uses the existing authorizer and introduces no permissions change, avoiding a separate authorization mechanism.

# Testing Guidelines

<details>
<summary>Testing Guidelines</summary>

## Testing by Dev

Verify that the Export Service uses the existing authorizer before returning the selected order's existing export. Further unit, integration and end-to-end coverage is unknown.

## QA Testing Focus Areas

Verify that an authorized agent receives the existing export for the selected order. The expected result when authorization fails and other regression areas are unknown.

## Scale

Scale scenarios, thresholds and regression requirements are unknown.

</details>

# Rollout Considerations

<details>
<summary>Rollout Considerations</summary>

## Feature Flag

Unknown.

## Backward Compatibility

The solution changes no contracts or schema. Other compatibility considerations are unknown.

## Upgrade Considerations

The solution requires no schema migration. Other upgrade considerations are unknown.

## Platform - Public Cloud Cost Estimation

Unknown.

</details>

# Open Questions

<details>
<summary>Open Questions</summary>

| **Question** | **Answer** |
|---|---|

</details>

# Checklists

<details>
<summary>Checklists</summary>

## Main Workflows

| **Item** | **Applicable** | **Details** |
|---|---|---|
| VPG Workflows | not applicable | No VPG workflow changes. |
| VRA Workflows | not applicable | Main Workflows are outside this design. |
| Undo | not applicable | Undo is outside scope. |

## Interfaces & Operations

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Alerts / Events / Tasks | Unknown | The subsection is affected, but the impact is not specified. |
| API | applicable | The UI requests an export from the Export Service. The existing contract is unchanged. |

## Resiliency

| **Item** | **Applicable** | **Details** |
|---|---|---|
| ZVM Restart | Unknown | |
| VRA Restart | Unknown | |
| Network Disconnections | Unknown | |
| Locking, Synchronization | Unknown | |

## Supportability

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Analytics (CallHome, Transmitter, Google Analytics) | Unknown | The subsection is affected, but the impact is not specified. |
| Tweaks | Unknown | The subsection is affected, but the impact is not specified. |
| Log Collection | Unknown | The subsection is affected, but the impact is not specified. |
| Log Parser | Unknown | The subsection is affected, but the impact is not specified. |

## Security

| **Item** | **Applicable** | **Details** |
|---|---|---|
| STRIDE analysis, Passwords, Data Validations | not applicable | No security behavior changes. |
| Authentication, Authorization | not applicable | The Export Service reuses the existing authorizer and adds no permissions. |
| New endpoints created and their security features | not applicable | No new contracts. |
| Used unauthenticated endpoints | not applicable | |
| Used unencrypted endpoints | not applicable | |
| New server endpoints | not applicable | No new contracts. |
| New secrets (incl. new places for existing secrets) | not applicable | |
| FIPS compliance | not applicable | No security behavior changes. |

## Containers \ Appliance Changes

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Was new container added? [New Container Checklist](https://site.atlassian.net/wiki/spaces/ZA/pages/2241921025) | Unknown | |
| New container expected resources (storage, CPU, Memory) | Unknown | |
| Any other appliance related changes | Unknown | |

## 3rd Party & Open Source Review & Deliverables

| **Component** | **Version** | **License** | **URL** | **Usage** |
|---|---|---|---|---|
| Unknown | Unknown | Unknown | Unknown | Unknown |

## External Deliverables Change

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Requires Change to Documentation? | Unknown | |
| Requires or affects Swagger? Was this executed? | Unknown | No contract changes are planned. |
| New Permissions or change in policies? | not applicable | The existing authorizer is reused without a permissions change. |
| Involves scripts or anything that isn't part of the binaries of the application? | Unknown | |

</details>

<!-- adf:ignore:start -->

# Source Material

| **Source** | **Kind** | **Contribution** |
|---|---|---|
| Current conversation | Grill conversation | Resolved the functional slice, deployable ownership, authorization choice, scope, diagram flow, checklist impact and material-risk assessment. |

<!-- adf:ignore:end -->
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# Prepare the selected order for export

<details>
<summary>Reviewers</summary>

| **Role** | **Name** |
|---|---|
| Author (Feature Lead) | Pending |
| Reviewers (Architect \ TL) | Pending |
| PO | Pending |
</details>

<!-- adf:toc -->

# Problem Statement and Goals

An agent needs to retrieve the existing export for a selected order. The Export Service must authorize the agent before returning the export.

# Glossary and Abbreviations

<details>
<summary>Glossary and Abbreviations</summary>

| **Term** | **Description** |
|---|---|
| Agent | The caller that requests an order export. |
| Export | The existing export prepared for the selected order. |
| Export Service | The deployable that authorizes the agent and returns the export. |

</details>

# Requirements

<details>
<summary>Requirements</summary>

<!-- adf:wide-table -->
| **#** | **Requirement** | **Priority** | **Details** | **Source** |
|---|---|---|---|---|
| 1 | An agent can retrieve the existing export for a selected order. | Pending |  | Pending |
| 1.1 | *The Export Service authorizes the agent before returning the existing export.* | Pending | • Reuse the existing authorizer.<br>• Unauthorized-agent handling is not yet specified. | Pending |

</details>

# Assumptions and Limitations

- The export already exists when the Export Service receives the request.
- No material risk has been identified.
- Other design details are not yet specified.

# Out of Scope

- Creating or modifying export contracts or schemas.
- Retry behavior.
- Undo behavior.

# Solution Overview

The Export Service owns one functional slice: prepare the selected order for export. It authorizes the requesting agent with the existing authorizer and returns the existing export. The change introduces no contracts or schema changes.

## Use cases

- **Retrieve an order export**: An authorized agent requests and receives the existing export for the selected order.

## Prepare the selected order for export

<details>
<summary>Prepare the selected order for export</summary>

```mermaid
sequenceDiagram
    actor UI
    participant ES as Export Service
    UI->>ES: Request export
    ES-->>UI: Return export
```

</details>

**Decisions**

- **Reuse the existing authorizer**: The Export Service must authorize the requesting agent. It uses the existing authorizer and introduces no permissions change.
- **Preserve existing contracts and schemas**: The slice returns the existing export. It introduces no contract or schema changes.

# Testing Guidelines

<details>
<summary>Testing Guidelines</summary>

## Testing by Dev

Verify that an authorized agent receives the existing export for the selected order and that an unauthorized agent does not receive the export. Additional unit, integration, and end-to-end coverage is not yet specified.

## QA Testing Focus Areas

Verify export retrieval and regression coverage for the existing authorization behavior. Additional QA focus areas are not yet specified.

## Scale

No Initiative-specific scale requirements or thresholds are specified.

</details>

# Rollout Considerations

<details>
<summary>Rollout Considerations</summary>

## Feature Flag

Not yet specified.

## Backward Compatibility

No contract or schema changes are introduced. Previous-version testing is not yet specified.

## Upgrade Considerations

No schema changes or removed components are planned. Other upgrade effects are not yet specified.

## Platform not yet specified - Public Cloud Cost Estimation

Not yet specified.

</details>

# Open Questions

<details>
<summary>Open Questions</summary>

| **Question** | **Answer** |
|---|---|

</details>

# Detailed Design

No detailed-design artifacts apply because the slice introduces no contract, schema, visual, prototype, research, or low-level diagram changes.

# Checklists

<details>
<summary>Checklists</summary>

- **Main Workflows**: Not applicable because the slice introduces no VPG workflows or undo behavior.
- **Security**: Not applicable because the Export Service reuses the existing authorizer and introduces no permissions change.

## Interfaces & Operations

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Alerts / Events / Tasks | Not applicable | No alerts, events, or tasks are introduced. |
| API | Not applicable | No contracts or schemas change. |

## Resiliency

| **Item** | **Applicable** | **Details** |
|---|---|---|
| ZVM Restart | Unknown | Not yet specified. |
| VRA Restart | Unknown | Not yet specified. |
| Network Disconnections | Unknown | Not yet specified. |
| Locking, Synchronization | Unknown | Not yet specified. |

## Supportability

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Analytics (CallHome, Transmitter, Google Analytics) | Not applicable | No analytics changes are introduced. |
| Tweaks | Not applicable | No tweaks are introduced. |
| Log Collection | Not applicable | No log-collection changes are introduced. |
| Log Parser | Not applicable | No log-parser changes are introduced. |

## Containers \\ Appliance Changes

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Was new container added? [New Container Checklist](https://site.atlassian.net/wiki/spaces/ZA/pages/2241921025) | Unknown | Not yet specified. |
| New container expected resources (storage, CPU, Memory) | Unknown | Not yet specified. |
| Any other appliance related changes | Unknown | Not yet specified. |

## 3rd Party & Open Source Review & Deliverables

| **Component** | **Version** | **License** | **URL** | **Usage** |
|---|---|---|---|---|
| Unknown | Unknown | Unknown | Unknown | Not yet specified. |

## External Deliverables Change

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Requires Change to Documentation? | Unknown | Not yet specified. |
| Requires or affects Swagger? Was this executed? | Unknown | Not yet specified. |
| New Permissions or change in policies? | Not applicable | The existing authorizer and permissions are unchanged. |
| Involves scripts or anything that isn't part of the binaries of the application? | Unknown | Not yet specified. |

</details>

<!-- adf:ignore:start -->

# Source Material

| **Source** | **Kind** | **Contribution** |
|---|---|---|
<!-- adf:ignore:end -->
````

</details>

### `toi` — 59.3% different

- Baseline: PASS.
- Candidate: PASS.
- Output bytes: 3,515 → 3,591.
- Skill read bytes: 62,346 → 29,057.
- Review: Preserve release metadata and TOC. Report missing facts instead of inventing details. Restrict exact diagnostics to the appropriate troubleshooting block.

<details>
<summary>Baseline output</summary>

````markdown
# TOI: Selected order export

> **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field).
> Not formal training. Consumed by teams to build formal training, documentation, lab activities, etc.

| Field | Value |
|---|---|
| Feature / topic | Selected order export |
| Product / component | Orders page |
| Version / release | 3.2 |
| Owner / presenter | Unknown |
| Related epic / Jira | Unknown |
| Design doc | Unknown |
| Demo / recording | Unknown |
| Date | 2026-12-18 |

<!-- adf:toc -->

## Overview

Selected order export lets Support export one selected order. The download completes on the **Orders** page.

## Motivation

The available evidence does not state the customer problem or measured benefit.

- Problem: Unknown
- Benefit / measured result: Unknown

## Prerequisites

### Permissions / roles

| Account / scope | Permission | Purpose |
|---|---|---|
| Signed-in agent | Export access | Export the selected order |

### Other requirements

- The order must exist.
- The agent must be signed in.

## How does it work?

A signed-in agent selects an existing order and starts the export. The system checks export access and downloads the order export.

### GUI

#### Export one selected order

The agent exports one existing order from the **Orders** page. The download completes on the same page.

The available evidence does not identify the export control or its exact title.

### Artifact structure

The source delegates artifact creation to the order. It does not define the filename, format, or contents.

### Normal path vs. fallback

- Normal: The system creates and returns the selected order export.
- Fallback: If the agent does not have export access, the system writes `EXPORT_DENIED` and returns no export.

## ⚠️ Limitations

- The available evidence covers only one selected order.
- Bulk export behavior is unknown.
- The user-visible response for denied export access is unknown.
- The export filename, format, and contents are unknown.

## Troubleshooting

### Verify the feature is working

1. Confirm that the order exists.
2. Confirm that the agent is signed in.
3. Confirm that the agent has export access.
4. Export one selected order from the **Orders** page.
5. Verify that the download completes.

### The download does not start

- Likely cause: The agent does not have export access.
- Where to look: Search the process output for `EXPORT_DENIED`.
- Fix / action: Give the agent export access, then retry the export.

### No denial message appears

- Likely cause: The available source records only the process output.
- Where to look: Check whether the process output contains `EXPORT_DENIED`.
- Fix / action: Escalate if the agent has export access and the download still does not complete.

## FAQ / Open questions

- Can an agent export more than one order? — Open: Confirm bulk export behavior. Owner: product team.
- What control starts the export? — Open: Confirm the exact control title and click sequence. Owner: product team.
- What does the export contain? — Open: Confirm the filename, format, and fields. Owner: engineering.
- What does the agent see when access is denied? — Open: Confirm the user-visible message. Owner: product team.
- How is the feature deployed? — Open: Confirm the deployable and release process. Owner: engineering.
- Why was the feature developed? — Open: Confirm the customer problem and expected benefit. Owner: product team.
````

</details>

<details>
<summary>Candidate output</summary>

````markdown
# TOI: Selected order export

> **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field).
> Not formal training. Consumed by teams to build formal training, documentation, lab activities, etc.

| Field | Value |
|---|---|
| Feature / topic | Selected order export |
| Product / component | Unknown |
| Version / release | 3.2 |
| Owner / presenter | Unknown |
| Related epic / Jira | Unknown |
| Design doc | Unknown |
| Demo / recording | Unknown |
| Date | 2026-12-18 |

<!-- adf:toc -->

## Overview

Selected order export lets Support export one selected order. The download completes on the Orders page.

## Motivation

The feature provides a one-order export workflow for Support. The available sources do not specify measured benefits or an external driver.

## Prerequisites

- An order exists.
- The agent is signed in.
- The agent has export permission.

## How does it work?

An agent requests an export for an order. The system checks the agent's export permission before it starts the order export.

If the agent has permission, the system runs the order export and returns its result. If the agent does not have permission, the system writes `EXPORT_DENIED` and returns no result.

### GUI

#### Export one selected order

On the Orders page, the agent selects an existing order and starts the export. The expected result is a completed download on the Orders page.

### Normal path vs. fallback

- Normal: The system runs the order export and returns its result.
- Permission denied: The system writes `EXPORT_DENIED`, returns `None`, and does not run the order export.

## Limitations

- The feature exports one selected order.
- An agent without export permission cannot export the order.
- The available sources do not define the downloaded file's name, format, or contents.

## Troubleshooting

### The export is denied

The agent might not have export permission. Confirm the agent's permission before retrying the export.

The denied path was verified locally with this command:

```console
python -c "from export import export_order; Agent=type('Agent',(),{'can_export':False}); Order=type('Order',(),{'export':lambda self:'download'}); print('RESULT=' + repr(export_order(Agent(), Order())))"
```

Expected and verified output:

```text
EXPORT_DENIED
RESULT=None
```

Escalate to DEV if the agent has the expected permission but the export remains denied.

### Verify the allowed export path

The allowed path was verified locally with an exporter stand-in:

```console
python -c "from export import export_order; Agent=type('Agent',(),{'can_export':True}); Order=type('Order',(),{'export':lambda self:'download'}); print('RESULT=' + repr(export_order(Agent(), Order())))"
```

Expected and verified output:

```text
RESULT='download'
```

This result confirms that the allowed path returns the order export result. It does not verify the production file format or browser download.

## FAQ / Open questions

- Open: What product or component contains the Orders page? — owner: DEV
- Open: What are the exact export control and user-visible permission error labels? — owner: Product team
- Open: What filename, format, and contents does the download use? — owner: DEV
- Open: What happens if the underlying order export fails? — owner: DEV
- Open: Does the feature provide a REST API or another client? — owner: DEV
- Open: Which logs confirm a successful production export? — owner: DEV
- Open: How is release 3.2 installed or upgraded? — owner: Release engineering
````

</details>
