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