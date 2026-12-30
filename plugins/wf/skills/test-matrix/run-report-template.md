# TEST matrix run report template

Use after executing an existing plan. Reference every result with an exact evidence path. Link only tracked evidence; render ignored or generated paths as code. Do not copy secrets or raw credentials.

## Summary

Overall result: `{{overallResult}}`.

| Field | Value |
|---|---|
| Plan | `{{planPath}}` |
| Run | `{{runId}}` |
| Executed | `{{dateOrTimestamp}}` |
| Target identity | `{{targetIdentity}}` |
| Host / URL / IP | `{{hostUrlOrIp}}` |
| Environment | `{{environment}}` |
| Version / build | `{{deployedVersionOrBuild}}` |
| Evidence root | `{{evidencePath}}` |

## Coverage

| Scope | Passed | Total | Result |
|---|---:|---:|---|
| `{{scope}}` | `{{passedCount}}` | `{{totalCount}}` | `{{result}}` |

State which planned cases were applicable, excluded, blocked, or not run.

## Results

| ID | Expected | Result | Observed | Evidence | Notes |
|---|---|---|---|---|---|
| `{{caseId}}` | `{{expected}}` | `{{result}}` | `{{observed}}` | `{{evidencePathOrTrackedLink}}` | `{{retryDeviationOrNone}}` |

Allowed result values: `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `N/A`. Record cleanup as a separate row or table.

## Evidence index

| Evidence | Purpose | Check |
|---|---|---|
| `{{evidencePathOrTrackedLink}}` | `{{whyNeeded}}` | `{{whatToVerify}}` |

Keep superseded attempts and identify the authoritative final evidence.

## Cleanup and restoration

| Check | Result | Evidence |
|---|---|---|
| Original configuration restored | `{{resultAndObservedState}}` | `{{path}}` |
| Owned test state removed | `{{resultAndObservedState}}` | `{{path}}` |
| Target health restored | `{{resultAndObservedState}}` | `{{path}}` |

Cleanup failure sets the overall result to `FAIL`.

## Deviations, retries, and residual risk

- `{{deviationOrNone}}`
- `{{retryAndSupersededEvidenceOrNone}}`
- `{{residualRiskOrNone}}`
