---
name: exploratory-testing
description: >-
  Autonomously explore features, systems and PR changes for reproducible runtime defects. Use for 'exploratory testing', 'explore this PR', 'explore this feature', 'edge cases in the running app'. Static review → `review`; regression suites → `testing`.
argument-hint: '[PR URL | change | feature | feature map | system] [limits]'
---

# Exploratory testing

Explore real behavior, guided by risk and observations. Run in caller session; report defects without fixing, committing or publishing. Assigned worker (route `charter`) → [Exercise charter](references/charter.md) only.

## Exploration model

- **Scope:** pinned revision in existing checkout, intended behavior, caller limits. PR → *Use `github` skill: read pinned PR diff and claims.* Retain head/base. Feature/system scope needs no diff. Skip changes without runtime impact or caller-excluded scope. Ask only for unresolved target, checkout or authority; no clone fallback.
- **Oracle:** expectations from requirements, contracts, feature-map proofs, claims and existing tests. PR without supplied requirements → *Use `github` skill: read PR initiative.* Exact linked tracker ID and nonempty description; comments only supplement. Record unavailable or ambiguous sources. Inferences → `derived`; findings/comments → suspicions. Prior proof applies only to matching revision, environment and conditions.
- **Coverage:** reachable user outcomes, interactions and failure paths, beyond scripted scenarios. *Use `testing` skill: discover test seams and suites.* If available, *Use `runtime` skill: discover environments, feature maps and API/GUI operations.* Maps inform scope, preconditions, operations and proofs; otherwise use docs, interfaces and tests. Record map gaps; setup/navigation ≠ proof of uncovered behavior.
- **Charters:** group related risks; favor state transitions, authorization, boundaries, concurrency and failures. Shape: ID `X-<n>`, question/suspicion and expected behavior with sources, feature IDs, seam/dependency modes, variants, stop rule and limits. Let discoveries guide variants, new charters, depth and batch size within risk, budget and isolation limits.

## Execution

*Use `challenge` skill: run isolated adversarial charters with rerun evidence.* One target per charter, criteria = expected vs suspicion, method = `exploratory-testing` route `charter`. Pass pinned revision, checkout, discovery, limits and prior evidence. Set `@outputPath` and `@outputBase` to `<destination>/charters/`.

Separate charter batches from claim proof. Preserve caller state; identify shared mutable resources for isolation.

## Output

Use supplied destination or `<repo-root>/tmp/exploratory-testing/<task-slug>-<run-id>/` (UTC timestamp + random suffix); keep evidence outside worktrees.

- `discovery.md`: scope/revision, oracle sources, feature/obligation IDs, seams, dependency modes, preflight and gaps.
- `charters/`: Challenge coverage, findings, replay commands and evidence.
- `explore.md`: bottom line `SKIPPED` (reason), `FIX REQUIRED` (verified defect IDs/titles) or `NO VERIFIED DEFECTS`. Add `INCOMPLETE` for unexercised scope. No defects ≠ approval.
- Each `FIX REQUIRED`: reproduced contradiction of requirement, claim, contract, map proof or existing test; expected/actual, replay, evidence and changed-path anchor when known. Derived-only deviations → observations.
- Charter verdicts and exercised scenarios (including passes), variants, dependency modes, refuted suspicions, observations, exclusions and blockers. Confirmed/refuted requires deciding execution; blocked/inconclusive is unexercised.

Return report path, required fixes and blockers first. Use relative links to retained evidence in reports; include cleanup blockers.

**Done when:** scope accounted for, fixes reproducible, links resolve and owned changes/resources removed or explicitly reported.
