---
name: exploratory-testing
description: >-
  Autonomously explore features, systems and PR changes for reproducible runtime defects. Use for 'exploratory testing', 'explore this PR', 'explore this feature', 'edge cases in the running app'. Static review → `review`; regression suites → `testing`.
argument-hint: '[PR URL | change | feature | feature map | system] [limits]'
---

# Exploratory testing

Find defects through execution. Run in the caller session; report, never fix, commit or publish. Assigned charter worker (route `charter`) → [Exercise charter](references/charter.md) only.

## Workflow

1. **Ground.** Resolve existing checkout, target revision and scope. PR → *Use `github` skill: read pinned PR diff and claims.* Retain head/base. Accept requirements, findings, prior proof, environment, budget and safety limits. Ask only for unresolved target, checkout or authority. No clone fallback.
2. **Destination.** Use supplied directory or `<repo-root>/tmp/exploratory-testing/<task-slug>-<run-id>/` (UTC timestamp + random suffix); keep evidence outside worktrees. Change-only scope without runtime impact (docs, tests, comments, mechanical edits) or excluded by caller → report `SKIPPED` with reason. Feature/system scope needs no diff.
3. **Expectations.** Requirements first; absent on a PR → *Use `github` skill: read PR initiative.* Resolve exact linked tracker ID and nonempty description; comments only supplement. Missing/ambiguous/inaccessible → record gap. Use contracts, feature-map proofs, claims and existing tests; label inferences `derived`. Findings/comments are suspicions. Reuse deciding prior proof only for matching revision, environment and conditions.
4. **Discover.** *Use `testing` skill: select test seams and discover suites.* If installed, *Use `runtime` skill: discover environments, feature maps and API/GUI operations.* Map requested or changed scope to reachable user outcomes, preconditions, operations and proofs. No map → use docs, interfaces and tests; record gap. Nearest map supports setup/navigation, not proof of uncovered behavior. Save sources, feature/obligation IDs, seams, dependency modes, preflight and blockers in `discovery.md`.
5. **Charter.** Prioritize risky behavior and interactions, state transitions, authorization, boundaries and failures. Merge shared mechanisms; max 8 charters per batch. Per charter: ID `X-<n>`, suspicion/source, expectation/source, feature IDs, seam/dependency modes, variations, stop rule and limits. Adapt to discoveries within budget; report unexercised scope.
6. **Execute.** *Use `challenge` skill: run isolated adversarial charters with rerun evidence.* One target per charter; criteria = expected vs suspicion; method skill `exploratory-testing`, route `charter`. Pass revision, checkout, discovery, limits and prior evidence. Set `@outputPath` and `@outputBase` to `<destination>/charters/`. Allow throwaway checks in assigned worktree only. Serialize shared mutable resources; separate charter batches from claim proof.
7. **Reconcile.** Read reports and coverage; confirmed/refuted requires deciding execution. Blocked/inconclusive → unexercised scope. Pursue new high-risk observations within budget. Preserve caller state; report unclean checkout or resource cleanup blockers.

## Output

Save `<destination>/explore.md` with relative links to retained evidence. Return path, required fixes and blockers first.

- Bottom line: `SKIPPED` (reason), `FIX REQUIRED` (verified defect IDs/titles) or `NO VERIFIED DEFECTS`. Add `INCOMPLETE` for unexercised scope. No defects ≠ approval.
- Context: revision/head/base, scope, oracle sources, discovery/map gaps.
- Each `FIX REQUIRED`: reproduced contradiction of requirement, claim, contract, map proof or existing test; expected/actual, replay command, evidence and changed-path anchor when known. Derived-only deviations → observations.
- Charter verdicts, exercised scenarios/variations and dependency modes (including passes), refuted suspicions, observations, exclusions, blockers and cleanup. Retain Challenge coverage and repros after cleanup.

**Done when:** scope accounted for, fixes reproducible, links resolve and owned changes/resources removed or explicitly reported.
