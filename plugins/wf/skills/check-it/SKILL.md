---
name: check-it
description: >-
  Create and execute minimal acceptance test plans (TEST matrices). Select the fastest sufficient existing tests or runtime feature-map scenarios; execute and report evidence. Use for 'create test matrix', 'run this matrix', 'test report', 'feature test plan', or 'testing matrix'.
disable-model-invocation: true
---

# Check it

Plan observable behavior or execute an existing matrix. Select the fastest sufficient checks; keep the plan in plain English and execution references in a separate run report.

| Route | Select when | Read fully |
|---|---|---|
| plan | Create or revise the test plan | [Plan template](template.md) and [example](example.md) |
| run | Execute an existing matrix and report results | [Run report template](run-report-template.md) |

Honor explicit routes. Infer `plan` from authoring requests and `run` from execute, test, or report requests. Ask only when ambiguous.

## Inputs

- Story or Epic IDs, title, acceptance criteria or change scope.
- Target system, stable component or deployable, project feature/sub-feature inventory when available.
- Plan destination or existing matrix path, evidence convention, cleanup owner.
- `run`: target revision, environment, authorized access; host or URL and deployed build when a running target is required.

Read repository instructions and relevant product, architecture, configuration and source documents. Discover available suites, feature maps and evidence conventions; never assume a CLI, runtime, deployable or access.

## Select checks

*Use `testing` skill: select existing tests for each criterion (read-only Select).* Inspect actual test names, setup, assertions, parameterized data and supported seams. *Use `runtime` skill: discover matching feature-map obligations and rollout procedures without executing them.* Reuse discovery for the same revision and environment.

Choose the fastest sufficient existing check per criterion across supported drivers. Compare time to deciding evidence, including build, startup, test data, execution and cleanup. Prefer the lowest sufficient seam unless a ready higher seam is faster. A test double cannot prove the real dependency, a service check cannot prove UI behavior, and application tests alone cannot prove rollout behavior. Combine checks only when needed; avoid duplicate coverage.

| Driver | Execution source |
|---|---|
| Unit | Existing unit test |
| API integration | Existing API integration or component test |
| API E2E | Existing automated API E2E test or API feature-map scenario |
| GUI E2E | Existing automated GUI E2E test or GUI feature-map scenario |
| Rollout | Runtime rollout procedure and observable proofs |

Map project levels by scope and fidelity, not suite name. Honor explicit required levels. Missing or ambiguous evidence source → coverage gap; do not invent, write or execute tests during planning.

## Plan

1. Resolve requirements, criteria, scope, stable target, evidence convention and cleanup ownership. Block on missing required inputs.
2. Select checks and only the necessary sub-features. Preserve execution order; list exact sub-feature IDs in `Feature / scope` and `Sub-features`, or identify inferred names when no inventory exists.
3. Fill the template. Keep `Run` environment- and build-neutral. Record configuration, original state, restoration, test data, identities, fixtures and ownership in `Prerequisites`. Copy supplied acceptance criteria verbatim and use the same story grouping in `Cases`.
4. Add one row per observable behavior and distinct data case needed to prove the criteria. Map each row to its story and AC IDs. Set `Driver` to the selected test type. Rephrase the test name or map obligation as plain-English `Scenario`, with relevant state, configuration and concrete inline/parameterized data. Derive `Act` and `Expected` from the actual action and assertions or named proofs. Include no source references, commands or results in cases.
5. Select the minimum sufficient cases for feature functionality. Exclude edge cases, infrastructure, auth, readiness, sign-in and generic navigation unless the feature or acceptance criteria cover them. Record uncovered criteria and missing checks in `Close` residual risk; mark the plan blocked.
6. Close with required observable proofs, restoration and cleanup checks.

**Done when:** every criterion maps to sufficient cases or an explicit gap; each case is resolvable from its driver, scenario, data, act and expected outcome; prerequisites have sources and cleanup owners; selected sub-features are listed.

## Run

1. Read the matrix fully. Block on unresolved placeholders, incomplete prerequisites, missing evidence convention or cleanup ownership. Verify plan revision, target revision, environment and access; verify deployed identity, URL or host and build for running-target cases. Capture original configuration before mutation.
2. Resolve each row against current tests or feature maps by driver, scenario, concrete data, action and expected proof. Check the actual assertions and dependency modes. Missing, stale or ambiguous match → `BLOCKED`; report the gap rather than substitute unrelated checks. Old `API` and `GUI` drivers mean API and GUI runtime E2E respectively; do not rewrite older plans.
3. Execute resolved cases in plan order:
   - Automated test → *Use `testing` skill: run the selected existing test* with the narrowest applicable filter matching the data case.
   - Feature-map scenario → *Use `runtime` skill: execute the scenario* with Scenario as Arrange, Act as Act and Expected as Assert; resolve and select matching obligations before mutation.
   - Rollout → *Use `runtime` skill: execute the documented rollout and verify the required outcome.*
4. Save raw evidence for every case under the planned evidence root, with stable case IDs and distinct attempt suffixes. Record the exact test method/function, source path, filter and data, or feature-map path and obligation IDs; for rollout, record the procedure reference. Judge only against the stated expectation and acceptance criteria. Record `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `N/A`; missing proof or zero collected tests cannot pass.
5. Preserve failed attempts and corrections. Explain reruns, changed fixtures, environment deviations and superseded evidence.
6. Restore configuration and remove run-owned state; cleanup failure makes the overall run `FAIL`.
7. Overall result: `FAIL` for any failure or failed cleanup; `BLOCKED` for incomplete required execution; `PASS` only if all applicable cases pass and cleanup succeeds.
8. Save a separate run report next to the matrix by default: `{{matrixStem}}-run-{{runId}}.md`.

**Done when:** every case has a result or explicit reason, each executed case references its exact source and inspectable evidence, attempts are distinguishable, cleanup is reported and the original plan is unchanged.

## Hard constraints

- **MUST NOT** execute or mutate a target, or write tests, on the `plan` route.
- **MUST NOT** add execution commands, source anchors or results to cases, or overwrite the plan or earlier evidence during a run.
- Judge application errors by the supplied criterion, not status code alone.
- Keep secrets out of plans, reports and evidence.
- Keep plans environment- and build-neutral. Record actual target metadata only in the report; use `N/A` with a reason for deployment-specific fields in source-only runs.

## Output

- `plan`: save the Markdown matrix with `Run`, `Prerequisites`, `Acceptance criteria`, `Close` and `Sub-features` collapsed. Return its absolute path, coverage gaps, blockers and assumptions.
- `run`: save the separate Markdown report. Return plan/report paths, overall result, evidence root, unresolved blockers and coverage counts.

Report blocked work explicitly; never emit success without proof.
