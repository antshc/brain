---
name: test-matrix
description: >-
  Create compact TEST matrices from stories, Epics and feature requirements. Select project-defined sub-features and define ordered API, GUI or Rollout cases with prerequisites, configuration, test data, evidence and cleanup. Use for 'create test matrix', 'write a test matrix', 'feature test plan', or 'testing matrix'.
---

# Test matrix

Create one terse scenario matrix for the requested story, Epic or feature. Plan observable behavior. Never execute or declare `PASS`.

Read [the scenario template](template.md) fully before drafting. Read [the e-commerce example](example.md) for a filled shape.

## Inputs

- Story or Epic IDs and title.
- Acceptance criteria or change scope.
- Target system, environment, URL or endpoint, and deployed version.
- Project-defined feature and sub-feature inventory, when available.
- Optional destination. Use the caller path or the repository's existing test-plan folder.

Target format: `<system-or-service> / <URL-or-endpoint> / <environment> / <deployed-version>`. Example: `Checkout service / https://staging.shop.example / staging / 2026.12.18.1`.

Before drafting, read repository instructions and relevant product, architecture, configuration, and source documents. Discover the project's evidence-path convention. Never assume a runtime feature map, CLI, deployable, or evidence directory.

## Create

1. Resolve requirements, terms, boundaries, target, version and evidence convention from caller inputs and project docs. Block on missing IDs, criteria, target version, or cleanup ownership.
2. Select only the sub-features that prove the requested behavior. Reuse the project's inventory and exact IDs. If no inventory exists, state the inferred sub-feature names.
3. Preserve selected sub-feature order. Put IDs in `Feature / version` parentheses and list them after `Close`.
4. Fill `Run` with story or Epic IDs, target/environment/version, deployable or component, and the project evidence path.
5. Fill `Prerequisites` with only `Configuration` and `Test data`. Record key values, original state, restore method, identities, fixtures, IDs, boundaries, invalid values, and cleanup ownership.
6. Add `Acceptance criteria` immediately after `Prerequisites`. Copy supplied criteria verbatim. For multiple stories, group rows by `User story` and keep the same grouping in `Cases`. Omit only when no criteria were supplied.
7. Add one `User story / AC IDs` field to every case. Add one row per observable workflow. Use prose only in `Scenario`; omit sub-feature IDs and keep state, data and config in the sentence.
8. Set `Driver` to `API`, `GUI`, or `Rollout`. Use one action in `Act` and one observable outcome in `Expected`.
9. Put required proof IDs in `Scenario` or `Expected`. Set `Result / Observed` to `NOT RUN / pending run`; populate it only from the run.
10. Exclude environment readiness, sign-in, and generic navigation unless the feature covers them.
11. Close with proof capture, configuration restore, test-state cleanup, and residual risk. Treat cleanup failure as `FAIL`.

**Done when:** every criterion maps to a case, every case has a driver and observable proof, every prerequisite has a source and cleanup owner, and no selected sub-feature is unlisted.

## Hard constraints

- **MUST NOT** add an `Execution commands` section.
- **MUST NOT** infer or execute a target mutation while authoring the matrix.
- Judge application errors by the supplied criterion; never treat a status code as a universal pass or fail.
- Keep test data and credentials distinct. Never write secrets, tokens, licenses, or passwords into the matrix.

## Output

- Save one Markdown matrix at the destination.
- Use the scenario template's headings, fields, table columns and status values. Keep `Run`, `Prerequisites`, `Acceptance criteria`, `Close`, and `Sub-features` collapsed with `<details>` blocks.
- Return the saved absolute path and blockers or unresolved assumptions.
- Report `blocked` when required IDs, criteria, target version, project conventions, or cleanup ownership remain unresolved. Never emit a success-shaped placeholder.
