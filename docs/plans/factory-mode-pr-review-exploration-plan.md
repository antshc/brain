# Factory Mode PR review and initiative exploration

## Goal

Select code-review axes from the PR and inspect every changed file. Run initiative review in `review code`. Factory Mode uses `challenge-this` to explore initiative behavior. Reuse the target repository’s testing and runtime skills. Allow throwaway tests in owned worktrees and retain runnable evidence for review.

## Decisions

| Area | Decision |
|---|---|
| Entry points | An explicit full PR review through `review` delegates to `factory-mode review`. Both `factory-mode review` and the Review phase of `factory-mode feature` call the explicit `review code` route. `review code` is terminal and returns directly to its caller. |
| Review guidance | The coordinator reads the axis guidance to select applicable rules from the pinned diff, group work, and decide how many fresh reviewers to launch. Workers receive their assigned paths and rule sections. Remove `--axes`. |
| Initiative coverage | `review code` resolves the PR-body work item, maps requirements to implementation, and returns static evidence and exploration inputs. Factory Mode executes exploratory testing and reconciles runtime evidence per requirement. |
| Runtime proof | Factory Mode invokes one `challenge-this` batch for initiative charters and remaining runnable claims. Reuse current evidence that already decides a claim. |
| Repository discovery | Testing discovers suites, fixtures, and suitable seams. The repo’s runtime skill, when present, discovers app launch, readiness, and teardown options. Pass paths, revision, scenario, and limits into those skills. |

## Flows

### Full PR review through Review

```text
Flow: Review request

1. Receive an explicit request for a full PR review.
2. Delegate to factory-mode review with the PR and checkout.
3. Return the Factory Mode outcome.
```

### Factory Mode review

```text
Flow: Factory Mode review of an existing PR

1. Resolve the PR, checkout, and evidence directory.
2. Invoke review code and retain its pinned revision and initiative result.
3. Determine blast-radius scope and frame runnable claims.
4. Run Factory Mode Evidence Pass.
5. Present the evidence and enter the human review handoff.
6. End.
```

### Factory Mode feature

```text
Flow: Factory Mode feature review phase

1. Reach Review after creating the feature PR.
2. Invoke review code and retain its pinned revision and initiative result.
3. Frame runnable claims for the feature PR.
4. Run Factory Mode Evidence Pass.
5. Present evidence and run human review if requested.
6. Resume at Address.
```

### Review code

```text
Flow: Review code

1. Pin head/base and read PR intent, manifest, and existing comments.
2. Read the review guidance. Select applicable axes and rules from the diff.
3. Decide the reviewer count from scope and risk. Assign every changed path and pass the applicable rules to each reviewer.
4. Run Initiative Review.
5. Join workers and reconcile coverage, requirements, and findings.
6. Return pinned refs, code findings, initiative findings, and exploration inputs.

Subflow A: Initiative Review

1. Resolve the initiative work item from the PR body.
2. If the description is unavailable, record the reason and return.
3. Map each requirement to implementation and record static gaps.
4. Return requirement IDs, expected behavior, static evidence, and runnable gaps.
```

### Shared Factory Mode evidence subflows

```text
Subflow A: Factory Mode Evidence Pass

1. Frame initiative charters from review code’s result when available.
2. Reuse deciding evidence and add remaining runnable claims to the batch.
3. Invoke challenge-this via Factory Mode Evidence at the reviewed SHA when targets exist.
4. For each initiative charter:
   → Run Explore Charter in its owned worktree.
5. Reconcile rerun results, blocked scope, requirement outcomes, and PR comments.
6. Return.

Subflow B: Explore Charter

1. Invoke testing Explore. Discover supported seams and fixtures.
2. If a running app is needed, invoke the repo runtime skill when present.
   → Otherwise use the documented launch path discovered by testing.
3. Exercise the expected behavior and vary relevant inputs, state, and failures.
4. Write and run the smallest throwaway test when needed to settle a result.
5. Capture commands, outcomes, and dependency modes. Stop owned runtime resources.
6. Return.
```

## Implementation order

1. **Organize the review guidance.** Use one reference under `plugins/wf/skills/review/references/` as the coordinator’s entry point. Keep the guidance in one file if it stays easy to scan. Link to the existing per-axis references where detail warrants its own file. For each axis, document when it applies and which review rules to give the worker. Include dispatch guidance in the same entry point.

   - `bugs` — Behavior, wiring, or contract changes. Check correctness, failure paths, and compatibility.
   - `quality-attributes` — Operational, capacity, or testability impact. Require a concrete consequence.
   - `code-smells` — Material restructuring or new design. Require a demonstrated maintenance cost.

   The coordinator reads the guide after inspecting the pinned diff. Group compatible axes under one reviewer for a small PR. Partition broad changes by subsystem using the existing 15-file/500-line guidance. Assign a dedicated reviewer when a risk warrants a specialist pass. Give each worker its paths and rule text or absolute rule references, plus the shared contract. Record selected rules, reviewer count, and per-axis coverage.

   Remove `--axes` from argument hints, parsing, docs, and all callers, including Factory Mode. Keep the work-item gate and initiative guidance in the code-review route. Trigger initiative review from the work-item reference independently of code-axis selection. Update `review/SKILL.md`, `review/playbooks/code.md`, and the shared contract. Keep distinctive checks such as host parity and API wire behavior available on demand. Move repeated evidence rules into the shared contract. Use an axis-keyed worker result and migrate its readers together. Report an applicability result for every changed path and selected axis. Treat test-only changes as reviewable where they change coverage or assertions. Keep Factory Mode’s blast-radius routing in its caller.

2. **Keep initiative review in `review code`.** Update `review/playbooks/code.md` and `review/references/initiative-review-guidance.md`. Resolve the PR-body work item, description, and supplementary confirmation comments in the review parent. Map requirements to implementation at the pinned revision, including missing behavior without a changed-line anchor. Return requirement IDs, expected behavior, static findings, and runnable gaps to the caller. Report missing, ambiguous, empty, or inaccessible work items and continue independent review. Factory Mode uses the returned initiative result to frame charters and reconcile runtime evidence.

3. **Wire Factory Mode to run exploration.** Update `install/assets/factory-mode/references/automated-review.md` and `evidence.md`, plus `playbooks/review.md` and the Feature post-implementation handoff. Route explicit full PR review requests from `review/SKILL.md` to `factory-mode review`. Give the explicit `code` route priority over that delegation. Update `factory-mode/playbooks/feature.md` so its Review phase calls the same Factory Mode review workflow as the existing-PR route and resumes at Address. Both routes explicitly invoke `review code` once per review pass. Use the returned initiative context to frame charter IDs, expected behavior, and seed scenarios. Pass those inputs, limits, and the output destination to `challenge-this` alongside typed claim targets. Preserve the existing design challenge. Reuse proof only when revision, setup, and exercised conditions match. Keep PR publication and thread disposition in the caller, with the reviewed-revision check and existing deduplication and anchor rules. Retain anchorless discrepancies in the summary.

4. **Add `Explore` to the installed testing skill.** Put the action in `plugins/wf/install/assets/testing/SKILL.md`. Reuse Discover and choose the smallest sufficient supported seam. Let repo-local testing and runtime skills discover their own options. Discover runtime only when a running service is needed. Passing existing tests can establish the conditions they exercised. Explore can vary inputs and follow observations within the charter. Capture requirement ID, SHA, setup and dependency mode, steps, expected and actual behavior, and unexercised scope.

5. **Authorize throwaway tests within exploration.** Reuse the repository’s test framework, fixtures, and behavior-owning entry point. Write a minimal temporary test when an existing check cannot capture the scenario or replay a discrepancy. Keep source changes within that test and its temporary setup in the assigned worktree. Preserve exact commands, output, and a replayable test copy or patch in the evidence directory. Keep runnable state until the coordinator rerun, then clean owned files and resources. Throwaway tests stay out of branch commits. Update `challenge-this/SKILL.md` and `adversary-prompt.md` so charter targets call `testing Explore`; ordinary targets keep their existing discovery and proof path. Record which scenarios ran even when they found zero failures.

## Validation

- A full PR review request enters `factory-mode review`. Both Factory Mode entry points call `review code` once and receive findings directly. A direct `review code` invocation completes without routing through Factory Mode. The feature route resumes at Address.

- The coordinator uses the review guide to select rules and reviewer count on small, large, and test-only PRs. Each worker receives its assigned paths and applicable rules. Verify complete coverage and removal of `--axes` from callers and public guidance.
- `review code` resolves and checks the initiative on direct calls and calls from either Factory Mode route. Cover changed wiring and requirements without a diff anchor. Both Factory Mode routes use the returned context for exploration. An unavailable initiative description leaves independent code review and proof running.
- Exercise a local app scenario with a repo runtime skill, then exercise the documented launch fallback. Record blocked scope when neither can supply the needed environment.
- Demonstrate a throwaway test that reproduces a discrepancy, survives coordinator replay, and is absent from the source checkout after cleanup. Verify that a passing charter still reports exercised conditions.
- Prove a claim once when charter evidence already settles it. Check stale-head handling, duplicate suppression, unanchored findings, and existing closure behavior.
- Run repository Markdown and workflow contract checks. Update tests that encode the old default axes, per-worker output, or Factory Mode proof order.
