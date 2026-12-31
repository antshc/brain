---
name: exploratory-testing
description: >-
  Autonomously explore features, systems and PR changes for reproducible runtime defects. Use for 'exploratory testing', 'explore this PR', 'explore this feature', 'edge cases in the running app'. Static review → `review`; regression suites → `testing`.
argument-hint: '[PR URL | change | feature | feature map | system] [limits]'
---

# Exploratory testing

Risk-based, adaptive exploration. Run in caller session. Report defects; no fixes, commits or publication. Assigned worker (route `charter`) → [Exercise charter](references/charter.md) only.

## Exploration

- **Scope:** existing checkout, pinned revision, caller limits. PR → *Use `github` skill: read pinned PR diff and claims.* Retain head/base. Feature/system scope needs no diff. Skip non-runtime or excluded changes. No clone fallback; ask only for unresolved scope, checkout or authority.
- **Oracle:** requirements, contracts, feature maps, claims, tests. Missing PR requirements → *Use `github` skill: read PR initiative.* Exact tracker ID and nonempty description; comments supplementary. Inferences → `derived`; findings → suspicions. Prior proof: matching revision, environment, conditions.
- **Coverage:** *Use `testing` skill: discover test seams.* If available, *Use `runtime` skill: discover feature maps and environments.* Map gaps → docs, interfaces, tests.
- **Charters:** risk, hypothesis, oracle, feature IDs, seam, budget, stop rule. ID `X-<n>`. Adapt to discoveries.

## Execution

*Use `challenge` skill: run isolated adversarial charters.* One target per charter; method = `exploratory-testing` route `charter`. Pass revision, checkout, discovery, limits, prior evidence and shared resources. Separate from claim proof. Set `@outputPath` and `@outputBase` to `<destination>/charters/`.

## Output

Destination: supplied or `<repo-root>/tmp/exploratory-testing/<task-slug>-<run-id>/` (UTC timestamp + random suffix). Outside worktrees.

- `discovery.md`: scope/revision, oracle, feature/obligation IDs, seams, dependencies, gaps.
- `charters/`: Challenge coverage and replay evidence.
- `explore.md`: `SKIPPED` (reason), `FIX REQUIRED` or `NO VERIFIED DEFECTS`; `INCOMPLETE` for unexercised scope. `FIX REQUIRED`: reproduced contradiction of requirement, claim, contract, map proof or existing test; derived-only deviations → observations. Include IDs, expected/actual, replay, anchors, coverage, verdicts, blockers, cleanup and relative links to evidence. Blocked/inconclusive → unexercised.

Return report path, defects and blockers first.
