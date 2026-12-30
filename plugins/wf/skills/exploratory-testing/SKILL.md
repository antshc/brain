---
name: exploratory-testing
description: >-
  Autonomously explore running product behavior, features, changes or PRs for reproducible defects. Use for 'exploratory testing', 'explore this PR', 'explore this feature', 'edge cases in the running app' or 'find runtime defects'. Static review → `review`; automated regression suites → `testing`.
argument-hint: '[PR URL | change | feature | feature map | system] [limits]'
---

# Exploratory testing

Discover behavior through execution, not source review. Own charter selection, execution and reporting; never fix product code, commit, or publish findings. Run orchestration in the caller session; an assigned charter worker reads only [Exercise charter](references/charter.md) and returns its evidence without spawning or invoking Challenge.

## Workflow

1. **Scope.** Resolve the existing checkout and pin the target revision; for a PR, *Use `github` skill: read pull requests and pinned diff evidence.* Retain head/base, PR claims, changed paths and caller exclusions. For a feature or system, pin its revision and the requested product scope, independent of any diff. Ask only for an unresolved target, checkout or required authority. Never clone a missing checkout. Accept requirements, findings, prior proof, environment, budget and safety limits from callers.
2. **Destination.** Use the supplied run directory or create `<repo-root>/tmp/exploratory-testing/<task-slug>-<run-id>/` (UTC timestamp and random suffix). Keep `discovery.md`, charter reports, repros and `explore.md` there, outside disposable worktrees. For change-only scopes, skip docs-, test-, comment-only or purely mechanical changes without runtime impact, and caller-excluded scope; record `SKIPPED` and reason. Explicit feature or system exploration needs no change.
3. **Expectations.** Use supplied requirements as oracle; cite IDs. For a PR without requirements, *Use `github` skill: read PR initiative.* Resolve its linked work item in the configured tracker (exact ID, full nonempty description; comments supplementary). Missing, ambiguous or inaccessible work item → record the gap. Ground remaining expectations in documented contracts, PR claims, feature-map proofs, existing tests and observed baselines; label inferred expectations `derived`. Findings and review comments are suspicions, not proof. Reuse deciding prior proof only at matching revision, environment and conditions.
4. **Discover.** *Use `testing` skill: select test seams and discover suites.* When installed, *Use `runtime` skill: discover environments, feature maps, UI and API operations.* Use feature maps to understand user outcomes, sub-features, dependencies, navigation, preconditions and observable proofs. Map changed paths or feature scope to reachable outcomes; without maps, infer scope from product docs, public interfaces and existing tests. Missing map → record gap; nearest map may help setup, not prove uncovered behavior. Save sources, suites, feature/obligation IDs, seams, dependency modes, preflight and unavailable commands in `discovery.md`.
5. **Charters.** Prioritize risky behaviors and unexpected interactions over scripted happy paths. Merge related mechanisms; at most 8 charters per batch, allocate remaining scope across batches or report exclusions. Derive variations from requirements, maps, state transitions, integration boundaries, authorization, failure paths and discoveries during execution. Apply [Exercise charter](references/charter.md) seam rules. Each charter specifies ID `X-<n>`, suspicion and source, expected behavior and source, feature/obligation IDs if available, seam, dependency modes, variations, stop rule (reproduce, refute or budget), resource and edit limits.
6. **Execute.** *Use `challenge` skill: adversarial execution with isolated worktrees and rerun evidence.* One target per charter, criteria = expected vs suspicion, method skill = `exploratory-testing` route `charter` (assigned-worker execution only). Pass pinned revision, source checkout, discovery, limits and prior evidence; `@outputPath` and `@outputBase` = `<destination>/charters/`. Allow throwaway tests only in assigned worktree, no production edits or commits. Shared mutable resources run serially. Keep charter batches separate from published-claim proof.
7. **Reconcile.** Read all reports. Confirmed suspicion requires a reproduced contradiction; refuted requires deciding execution. Blocked/inconclusive → unexercised scope. Passing tests cover exercised conditions only. Check run-created resources and checkout changes; preserve caller-owned state, report cleanup blockers. Follow new high-risk observations while within budget; otherwise record them as unexercised.

## Output

Save `<destination>/explore.md` with relative links to retained evidence and return its path, required fixes and blocked scope first.

- Bottom line: `SKIPPED` with reason, `FIX REQUIRED` with verified defect IDs/titles, or `NO VERIFIED DEFECTS`. Add `INCOMPLETE` for blocked or inconclusive scope; zero defects is not approval.
- Context: revision/head/base, scope, oracle sources, discovery and map gaps.
- Each `FIX REQUIRED`: violated requirement, stated claim, documented contract, map proof or existing test; rerunnable command, expected vs actual, evidence and changed-path anchor when known. A derived-only deviation is an observation, not a defect.
- Charter verdicts, scenarios and variations exercised (including passing ones), dependency modes, refuted suspicions, derived observations, unexercised scope, blockers and cleanup state. Retain Challenge coverage and repros after worktree cleanup.

**Done when:** every scoped outcome or charter has an exercised verdict, exclusion or blocker; fixes are reproducible; evidence links resolve; no run-owned checkout changes or resources remain unaccounted for.
