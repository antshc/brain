# TEST matrix template: scenarios

Use for one observable workflow per row. Copy one block per feature.

## Run

<details>
<summary>Expand</summary>

| Field | Value |
|---|---|
| Feature / version | `{{storyOrEpicId}}: {{title}} ({{orderedSubFeatures}})` |
| User story / Epic IDs | `{{storyOrEpicIds}}` |
| Target / environment | `{{systemOrService}} / {{targetUrlOrEndpoint}} / {{environment}} / {{deployedVersion}}` |
| Surface / deployable | `{{surface}} / {{componentOrDeployable}}` |
| Run / evidence | `{{runId}} / {{evidencePath}}` |

Target example: `Checkout service / https://staging.shop.example / staging / 2026.12.18.1`.

</details>

## Prerequisites

<details>
<summary>Expand</summary>

| Category | Required state |
|---|---|
| Configuration | `{{configurationKey}}={{configurationValue}}; original {{originalValue}}; {{applyMethod}}; {{restoreMethod}}` |
| Test data | `{{idsNamesIdentitiesFixturesBoundariesAndInvalidValues}}` |

Stop if a prerequisite lacks a source, owner, value, or cleanup path.

</details>

## Acceptance criteria

<details>
<summary>Expand</summary>

| User story | AC ID | Criterion |
|---|---|---|
| `{{userStory}}` | AC01 | `{{verbatimAcceptanceCriterion}}` |

</details>

## Cases

| ID | User story / AC IDs | Scenario | Driver | Act | Expected | Result / Observed |
|---|---|---|---|---|---|---|
| T01 | `{{userStory}} / AC01` | `{{oneLineProseScenario}}` | `{{driver}}` | `{{oneAction}}` | `{{observableResult}}` | `NOT RUN / {{observationFromRun}}` |

Allowed `{{driver}}` values: `API`, `GUI`, or `Rollout`.

Use one workflow per row. Keep requirement, state, data, and config in one concise prose Scenario. List every covered criterion in `User story / AC IDs`. Exclude environment readiness, sign-in, and generic navigation unless the feature covers them.

Fill `Result / Observed` from the run. Use `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `N/A` plus the observed status, response, state, or UI result. Record every row independently. Cleanup failure changes the run to `FAIL`.

## Close

<details>
<summary>Expand</summary>

| Check | Result |
|---|---|
| Required proofs captured | `{{yesNoAndGap}}` |
| Original configuration restored | `{{yesNo}}` |
| Owned test state removed | `{{yesNo}}` |
| Residual risk | `{{noneOrGap}}` |

</details>

## Sub-features

<details>
<summary>Expand</summary>

Selected in execution order: `{{orderedSubFeatures}}`.

Project inventory: `{{subFeatureInventoryPathOrUrl}}`.

</details>
