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