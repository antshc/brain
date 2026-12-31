# TEST matrix run report template

Use after executing an existing plan. Record the resolved execution source and exact evidence path for every executed case; explain missing matches or evidence for unrun cases. Link only tracked evidence; render ignored or generated paths as code. Do not copy secrets or raw credentials.

## Summary

Overall result: `{{overallResult}}`.

| Field | Value |
|---|---|
| Plan | `{{planPath}}` |
| Run | `{{runId}}` |
| Executed | `{{dateOrTimestamp}}` |
| Target identity | `{{targetIdentity}}` |
| Host / URL / IP | `{{hostUrlOrIp}}` |
| Source revision | `{{targetRevision}}` |
| Environment | `{{environment}}` |
| Version / build | `{{deployedVersionOrBuild}}` |
| Evidence root | `{{evidencePath}}` |

## Coverage

| Scope | Passed | Total | Result |
|---|---:|---:|---|
| `{{scope}}` | `{{passedCount}}` | `{{totalCount}}` | `{{result}}` |

State which planned cases were applicable, excluded, blocked, or not run.

## Results

| ID | Driver | Execution source | Expected | Result | Observed | Evidence | Notes |
|---|---|---|---|---|---|---|---|
| `{{caseId}}` | `{{driver}}` | {{resolvedSourceOrGap}} | `{{expected}}` | `{{result}}` | `{{observed}}` | `{{evidencePathOrTrackedLink}}` | `{{retryDeviationOrNone}}` |

Execution source: exact test method/function, source path or tracked link, selected filter and data case; or feature-map path and obligation IDs; or rollout procedure reference. Record the actual command, source revision and dependency modes in evidence or Notes. Use N/A with reason for a host or deployed build in source-only runs. For unresolved execution sources, name the gap rather than a test or map ID.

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
