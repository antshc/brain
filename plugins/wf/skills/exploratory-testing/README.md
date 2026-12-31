# Exploratory testing

Run autonomous, risk-driven testing from a natural-language request, a user story, a feature, a whole system or a PR. The skill discovers test seams and feature maps, creates charters, exercises variations and saves reproducible evidence. It does not fix code or publish findings.

## Usage

Run from an existing checkout with the WF plugin installed. Install the repository-level testing and runtime skills through the WF installer; runtime is especially useful when the repository has feature maps.

| Goal | Example |
|---|---|
| Explore a feature | `/exploratory-testing Explore checkout and payment failure paths` |
| Explore a system | `/exploratory-testing Explore the API locally; 30-minute budget` |
| Explore a user story | `/exploratory-testing https://github.com/owner/repo/issues/42` |
| Explore a PR | `/exploratory-testing https://github.com/owner/repo/pull/42` |
| Use feature maps | `/exploratory-testing Explore authentication using the feature maps; local only` |
| Scope to a known map | `/exploratory-testing Explore feature-map obligation AUTH-01 and adjacent state transitions` |
| Continue by risk | `/exploratory-testing Continue from <report-path>` |
| Deepen selected anomalies | `/exploratory-testing Continue from <report-path>; investigate A-1 and R-2` |

Feature maps are optional. Supply paths or obligation IDs when known; otherwise the skill discovers maps from the repository. Maps explain user outcomes, prerequisites, UI/API operations and expected proofs. Exploratory charters go beyond their scripted steps to probe unexpected behavior.

Optional inputs: requirements, suspected defects, environment, time/variation budget, allowed test resources and report destination. Routine local decisions are autonomous; real/shared resources follow repository safety and authorization rules.

## Iterations

Initial exploration is broad and shallow. The report lists risks and anomalies worth deeper investigation. Follow-up invocations use the same report; specify IDs to investigate (e.g. "Deepen A-1 and R-2"), or let the agent choose by risk. Each invocation runs one iteration unless more are requested.

## Results

The orchestrator consolidates parallel charters into one report at `tmp/exploratory-testing/<task-slug>-<run-id>/explore.md`. Optional replay scripts, logs and other evidence stay in isolated folders under `evidence/iteration-<n>/`.

Example report:

```markdown
# Exploratory testing

Scope: Checkout. Revision: abc123. Environment: local API.

## X-1 — Payment processing

Iteration: 1.

| Case | Expected | Actual | Verdict |
|---|---|---|---|
| Duplicate payment | Rejected | Charged twice | Fail |
| Payment timeout | Retry | Retried | Pass |

**FIX REQUIRED — Duplicate charge.** Reproduce: `python evidence/iteration-1/X-1/duplicate-payment.py`. [Response evidence](evidence/iteration-1/X-1/responses.json).

## X-2 — Order cancellation

Iteration: 1.

| Case | Expected | Actual | Verdict |
|---|---|---|---|
| Cancel pending order | Cancelled | Cancelled | Pass |
| Cancel shipped order | Rejected | Rejected | Pass |

## Risks and anomalies

| ID | Signal | Risk | Evidence | Next probe | Status |
|---|---|---|---|---|---|
| A-1 | Slow retry response | Stuck payment | X-1 retry | Repeat under load | Open |
| R-2 | Untested cancellation during retry | Invalid order state | X-2 coverage gap | Race cancellation and retry | Open |

## Summary

- Iteration: 1
- Charters: 2
- Cases: 4
- Verified defects: 1
- Open risks/anomalies: A-1, R-2
- Blockers: None
```

Factory Mode invokes the skill automatically during PR verification. Direct invocations work without a PR, and findings remain local.
