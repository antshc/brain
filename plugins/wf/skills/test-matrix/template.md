# TEST matrix plan template: scenarios

Plan only. Use for one observable workflow per row. Copy one block per feature.

## Run

<details>
<summary>Expand</summary>

| Field | Value |
|---|---|
| Feature / scope | `{{storyOrEpicId}}: {{title}} ({{orderedSubFeatures}})` |
| User story / Epic IDs | `{{storyOrEpicIds}}` |
| Surface / deployable | `{{surface}} / {{componentOrDeployable}}` |
| Planned evidence root | `{{evidencePath}}` |
| Default report path | `{{matrixStem}}-run-{{runId}}.md` |

Keep this plan reusable across environments and builds. Record the actual host, URL or IP, environment, version, and build in the run report.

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

| ID | User story / AC IDs | Scenario | Driver | Act | Expected |
|---|---|---|---|---|---|
| T01 | `{{userStory}} / AC01` | `{{oneLineProseScenario}}` | `{{driver}}` | `{{oneAction}}` | `{{observableResult}}` |

Allowed `{{driver}}` values: `API`, `GUI`, or `Rollout`.

Use one workflow per row. Keep requirement, state, data, and config in one concise prose Scenario. List every covered criterion in `User story / AC IDs`. Exclude environment readiness, sign-in, and generic navigation unless the feature covers them. Do not add execution results to this plan.

## Close

<details>
<summary>Expand</summary>

| Check | Required run outcome |
|---|---|
| Required proofs captured | `{{proofIdsAndVerification}}` |
| Original configuration restored | `{{expectedRestoredState}}` |
| Owned test state removed | `{{ownedItemsAndVerification}}` |
| Residual risk | `{{noneOrGap}}` |

</details>

## Sub-features

<details>
<summary>Expand</summary>

Selected in execution order: `{{orderedSubFeatures}}`.

Project inventory: `{{subFeatureInventoryPathOrUrl}}`.

</details>
