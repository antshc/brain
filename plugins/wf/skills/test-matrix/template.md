# TEST matrix plan template: scenarios

Plan only. Use one observable behavior per row. Copy one block per feature.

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

Keep this plan reusable across environments and builds. Record the actual target revision, environment, and applicable deployment metadata in the run report.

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
| T01 | `{{userStory}} / AC01` | {{plainEnglishScenarioWithInlineData}} | `{{driver}}` | {{oneAction}} | {{observableResult}} |

Allowed `{{driver}}` values: `Unit`, `API integration`, `API E2E`, `GUI E2E`, or `Rollout`.

Rephrase the selected test or feature-map scenario in plain English, with relevant inline or parameterized data, state and config. Derive Act and Expected from its actual behavior and proof. List every covered criterion in `User story / AC IDs`. Do not include source anchors, method names, map obligation IDs, commands or execution results in cases. Record uncovered criteria in Close.

## Close

<details>
<summary>Expand</summary>

| Check | Required run outcome |
|---|---|
| Required proofs captured | `{{observableProofsAndVerification}}` |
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
