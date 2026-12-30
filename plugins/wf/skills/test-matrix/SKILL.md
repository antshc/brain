---
name: test-matrix
description: >-
  Create and run TEST matrices from stories, Epics and requirements. Plan ordered API, GUI or Rollout cases, then execute an existing matrix and produce an evidence-referencing run report. Use for 'create test matrix', 'run this matrix', 'test report', 'feature test plan', or 'testing matrix'.
---

# Test matrix

Plan observable behavior in one matrix, or execute an existing matrix and save a separate evidence-referencing run report. Preserve the plan during execution.

| Route | Select when | Read fully |
|---|---|---|
| plan | Create or revise the test plan | [Plan template](template.md) and [example](example.md) |
| run | Execute an existing matrix and report results | [Run report template](run-report-template.md) |

Honor explicit routes. Infer `plan` from authoring requests and `run` from execute, test, or report requests. Ask when the requested operation is ambiguous.

## Inputs

- Story or Epic IDs and title.
- Acceptance criteria or change scope.
- Target system or service and stable deployable identity.
- Project-defined feature and sub-feature inventory, when available.
- Plan destination or existing matrix path.
- `run`: environment, host or URL, deployed version or build, authorized target access, evidence path convention and cleanup owner.

Read repository instructions and relevant product, architecture, configuration, runtime, and source documents. Discover the project's evidence-path convention. Never assume a runtime feature map, CLI, deployable, target access, or evidence directory.

## Plan

1. Resolve requirements, terms, boundaries, stable target system, and evidence convention from caller inputs and project docs. Block on missing IDs, criteria, or cleanup ownership.
2. Select only the sub-features that prove the requested behavior. Reuse the project's inventory and exact IDs. If no inventory exists, state the inferred sub-feature names.
3. Preserve selected sub-feature order. Put IDs in `Feature / scope` parentheses and list them after `Close`.
4. Fill `Run` with story or Epic IDs, stable deployable or component, planned evidence root and a report path based on the matrix and run ID. Exclude environment-specific hosts, URLs, IP addresses, versions, and builds.
5. Fill `Prerequisites` with only `Configuration` and `Test data`. Record key values, original state, restore method, identities, fixtures, IDs, and cleanup ownership.
6. Add `Acceptance criteria` immediately after `Prerequisites`. Copy supplied criteria verbatim. For multiple stories, group rows by `User story` and keep the same grouping in `Cases`. Omit only when no criteria were supplied.
7. Add one `User story / AC IDs` field to every case. Add one row per observable workflow. Use prose only in `Scenario`; omit sub-feature IDs and keep state, data and config in the sentence.
8. Set `Driver` to `API`, `GUI`, or `Rollout`. Use one action in `Act`, one observable outcome in `Expected`, and no result or observed column.
9. Put required proof IDs in `Scenario` or `Expected`. Name artifacts and required observations without inventing execution output.
10. Select the minimum high-level cases that prove the acceptance criteria. Test feature functionality only. Exclude edge cases. Exclude infrastructure, auth, environment readiness, sign-in and generic navigation unless the feature covers them.
11. Close with proof capture, configuration restore, test-state cleanup, and residual risk. Treat cleanup failure as `FAIL`.

**Done when:** every criterion maps to a case, every case has a driver and observable proof, every prerequisite has a source and cleanup owner, every case is needed to prove a criterion, and no selected sub-feature is unlisted.

## Run

1. Read the matrix fully. Block on unresolved placeholders, incomplete prerequisites, missing evidence convention, or cleanup without an owner. Also block when run inputs omit the target identity, environment, host or URL, deployed version or build, or access.
2. Verify target identity and plan revision. Capture target metadata and original configuration before mutation.
3. Save raw evidence for every executed action under the planned evidence root. Use stable case IDs and attempt suffixes; never overwrite an earlier failed or invalid attempt.
4. Execute cases in plan order. Judge only against `Expected` and its acceptance criteria. Record `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `N/A` per case after comparing observation with expectation.
5. Preserve failed attempts and corrections. Explain reruns, changed fixtures, environment deviations and superseded evidence in the report.
6. Restore configuration and remove owned state. Cleanup failure makes the overall run `FAIL`.
7. Derive `PASS` only when every applicable case passes and cleanup succeeds. Derive `FAIL` for any failed case or cleanup. Derive `BLOCKED` when required execution cannot complete; do not report unverified success.
8. Save a separate Markdown report next to the matrix by default: `{{matrixStem}}-run-{{runId}}.md`. Never rewrite cases, expectations, or results into the plan.

**Done when:** every planned case has a result or explicit reason, every result references inspectable evidence, retries are distinguishable, cleanup is reported, and the original plan is unchanged.

## Hard constraints

- **MUST NOT** execute or mutate a target on the `plan` route.
- **MUST NOT** add an `Execution commands` section to a plan.
- **MUST NOT** overwrite the plan or earlier evidence during a run.
- Judge application errors by the supplied criterion; never treat a status code as a universal pass or fail.
- Keep test data and credentials distinct. Never write secrets, tokens, licenses, or passwords into plans, reports, or evidence.
- Keep plans environment- and build-neutral. Record actual host, URL or IP, environment, version, and build only in the run report.

## Output

- `plan`: save one Markdown matrix; keep `Run`, `Prerequisites`, `Acceptance criteria`, `Close`, and `Sub-features` collapsed with `<details>` blocks; return its absolute path and blockers or assumptions.
- `run`: save one Markdown report; return the plan and report absolute paths, overall result, evidence root, unresolved blockers and concise coverage counts.
- Report `blocked` when required plan inputs, evidence convention, or cleanup ownership remain unresolved. On `run`, also report `blocked` for unresolved target identity, environment, host or URL, deployed version or build, or access. Never emit a success-shaped placeholder.
