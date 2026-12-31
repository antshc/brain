---
name: exploratory-testing
description: >-
  Autonomously explore features, systems and PR changes for reproducible runtime defects. Use for 'exploratory testing', 'explore this PR', 'explore this feature', 'edge cases in the running app'. Static review → `review`; regression suites → `testing`.
argument-hint: '[request] [limits]'
---

# Exploratory testing

Risk-based, adaptive exploration. Run in caller session. Report defects; no fixes, commits or publication. Assigned worker (route `charter`) → [Exercise charter](references/charter.md) only.

## Exploration

Derive scope and oracle from the user request (prose, PR, user story, feature map) and referenced artifacts using applicable skills. Pinned revision (PR head/base), existing checkout, caller limits. Skip non-runtime or excluded changes. No clone fallback; ask only for unresolved scope, checkout or authority.

Ground expectations in requirements, contracts, feature maps, claims and tests. Inferences → `derived`; findings → suspicions. Prior proof: matching revision, environment, conditions.

- **Coverage:** *Use `testing` skill: discover test seams.* If available, *Use `runtime` skill: discover feature maps and environments.* Map gaps → docs, interfaces, tests.
- **Charters:** risk, hypothesis, oracle, feature IDs, seam, budget, stop rule. ID `X-<n>`. Adapt to discoveries.

## Execution

*Use `challenge` skill: run isolated adversarial charters.* One target per charter; method = `exploratory-testing` route `charter`. Pass revision, checkout, discovery, limits, prior evidence and shared resources. Separate from claim proof. Return inline; omit `@outputPath`. Set `@outputBase` to `<destination>/evidence/`.

## Output

Orchestrator alone writes `<destination>/explore.md`; consolidate independent results by charter ID, deduplicate defects. Destination: supplied or `<repo-root>/tmp/exploratory-testing/<task-slug>-<run-id>/` (UTC timestamp + random suffix). Outside worktrees.

- Title: Exploratory testing; scope, revision and environment.
- Per charter: `## X-<n> — <title>`; oracle/source, feature IDs, seam/dependency modes. Columns: `Case,Expected,Actual,Verdict` (`Pass`, `Fail`, `Observed`, `INCOMPLETE`, `SKIPPED`). Blocked/inconclusive → `INCOMPLETE` with reason.
- Per verified defect: `FIX REQUIRED`, expected/actual, replay, anchor and relative links to evidence. Reproduced contradiction of requirement, claim, contract, map proof or existing test; derived-only deviations → observations.
- Summary: charter/case counts, unique verified defects, unexercised scope, blockers and cleanup. No global pass/fail verdict. Excluded/non-runtime scope → `SKIPPED` with reason.

Return report path, defects and blockers first.
