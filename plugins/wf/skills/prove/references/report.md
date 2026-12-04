# Report

Delivery reference for the orchestrator. Only the orchestrator writes reports; workers return inline.

## Location

- Default: the agent harness session workspace, `<session>/files/prove/<id>-<claim-slug>.md`; no session workspace → `@repoRoot/tmp/prove/<id>-<claim-slug>.md`. Save outside owned worktrees.
- Request names a location → save there; resolve a relative path against `@outputBase`, else `@repoRoot`; a folder gets `<id>-<claim-slug>.md` per claim. Conflicting locations → ask before writing.

## Sections

**Question** (Frame block, intent, exclusions), then the worker's **Method**, **Observation**, **Conclusion**, **Evidence** and requested framing fields, with the Verify rerun added to Observation or reused evidence provenance recorded, then **Cleanup** (owned resources, removed/retained status, cleanup owner, leftovers).

## Return to caller

Return only pointers, as clickable links:

```text
Prove reports — read each in full before using its conclusion:
- <id>: <claim> → <absolute path> (<strategy>; confirmed | refuted | inconclusive | blocked: <reason>)
```
