# High-level Design (HLD) Output Template

Instantiate this template at `docs/ongoing/{{initiativeSlug}}.md`. Remove every hidden instruction from the populated document. Every Mermaid fence needs an enclosing expand; reuse an existing artifact expand. Preserve structural Confluence markers.

````markdown
# {{initiativeName}}

<!-- Jira epic link in [ID: title](link) format. -->

<details>
<summary>Reviewers</summary>

| **Role** | **Name** |
|---|---|
| Author (Feature Lead) | |
| Reviewers (Architect \ TL) | |
| PO | |
</details>

<!-- adf:toc -->

# Problem Statement and Goals

<!-- User-facing problem, motivation and goal. Terse and nontechnical. -->

{{problemAndGoals}}

# Glossary and Abbreviations

<details>
<summary>Glossary and Abbreviations</summary>

| **Term** | **Description** |
|---|---|
| {{term}} | {{description}} |

</details>

# Requirements

<details>
<summary>Requirements</summary>

<!-- Sync with PO. Obtain PO approval for Dev team requirements. Top-level stakeholder rows, numbered italic functional sub-rows. Details only on functional rows: unlabeled Business rule and Edge case bullets. Source: PO or Dev team. -->

<!-- adf:wide-table -->
| **#** | **Requirement** | **Priority** | **Details** | **Source** |
|---|---|---|---|---|
| 1 | {{stakeholderRequirement\|states the desired outcome}} | {{priority\|MVP / Should have / Nice to have}} |  | {{requirementSource\|PO / Dev team}} |
| 1.1 | *{{functionalRequirement\|states the required behavior}}* | {{priority\|MVP / Should have / Nice to have}} | • {{businessRule\|State invariants, or None.}}<br>• {{edgeCase\|Boundary handling, or None.}} | {{requirementSource\|PO / Dev team}} |
| 1.2 | *{{functionalRequirement\|states the required behavior}}* | {{priority\|MVP / Should have / Nice to have}} | • {{businessRule\|State invariants, or None.}}<br>• {{edgeCase\|Boundary handling, or None.}} | {{requirementSource\|PO / Dev team}} |
| 2 | {{stakeholderRequirement\|states the desired outcome}} | {{priority\|MVP / Should have / Nice to have}} |  | {{requirementSource\|PO / Dev team}} |

</details>

# Assumptions and Limitations

<!-- Limitations: requirements unmet. Assumptions: conditions required for validity. -->

{{assumptionsAndLimitations}}

# Out of Scope

<!-- Expected scope explicitly excluded. -->

{{outOfScope}}

# Current State

<!-- Explicit request only. Describe and diagram pre-change state. Highlight affected components. -->

<details>
<summary>Current State</summary>

{{currentState}}

</details>

# Solution Overview

<!-- User-facing solution. Terse and nontechnical. -->

{{solutionOverview}}

<!-- Building Block View when enabled by the HLD playbook. Give each block a bold-named responsibility bullet. -->

<details>
<summary>Building Block View</summary>

{{architectureRepresentationDiagram}}

</details>

- **ElementName**: {{DiagramElementResponsibility| 1-3 sentences}}
- **ElementName**: {{DiagramElementResponsibility| 1-3 sentences}}

**{{the flow title| Cross Deployable Flow}}**

<!-- Cross Deployable Flow only when multiple deployables participate. Use producer output. -->

<details>
<summary>Cross Deployable Flow</summary>

{{crossDeployableFlowDiagram}}

</details>

## Use cases
<!-- One bullet per actor goal, with relevant circumstances. -->

- **{{Use case title}}**: {{Use case description}}

## {{functionalSliceTitle}}

<!-- One block per distinct behavior. Keep method/contract details in Detailed Design. -->

<!-- One current-mode sequence diagram. Title names behavior without a diagram-type prefix. Use producer output. -->

<details>
<summary>{{functionalSliceTitle}}</summary>

{{functionalSliceBehaviorDiagram}}

</details>

**Decisions**

{{compactDecisions| one or more compact bullets rendered from the Decisions reference }}

# Testing Guidelines

<details>
<summary>Testing Guidelines</summary>

## Testing by Dev

<!-- Dev manual, unit, integration and end-to-end coverage. -->

{{unitIntegrationAndEndToEndCoverage}}

## QA Testing Focus Areas

<!-- QA focus, regressions and stages, including mocks/integration where relevant. -->

{{qaFocusAndRegressionAreas}}

## Scale

<!-- Scale impact: memory, RPO/RTO, performance. Scenarios, VM/host/volume counts, I/O, thresholds. State QA regression and Initiative-specific scale needs. -->

{{scaleScenariosAndThresholds}}

</details>

# Rollout Considerations

<details>
<summary>Rollout Considerations</summary>

## Feature Flag

<!-- Decision and rationale for disabling via flag or tweak. -->
<!-- Added/changed/deleted tweaks: Tweak name, Default, Description. -->

{{featureFlagAndReason}}

## Backward Compatibility

<!-- Backward compatibility and previous-version testing. -->

{{backwardCompatibility}}

## Upgrade Considerations

<!-- Upgrade effects, schema changes and removed components. -->

{{upgradeConsiderations}}

## {{Platform}} - Public Cloud Cost Estimation
<!-- Affected platforms, e.g. VC, VCD, AWS, Azure, AVS, SCVMM, VME, GCVe. -->
<!-- Public-cloud dev compute, storage and other costs. Round up to $500 increments. -->

{{costEstimateInFiveHundredDollarIncrements}}

</details>

# Open Questions

<details>
<summary>Open Questions</summary>

<!-- User-owned. Leave empty on creation and preserve entries on update. -->

| **Question** | **Answer** |
|---|---|

</details>

# Detailed Design
<!-- One block per reviewable artifact in playbook order. Omit empty children and unused Artifact links. Use producer output and supported design consequences. -->

## {{artifactTitle}}

<details>
<summary>{{artifactTitle}}</summary>

**Evidence summary:** {{conciseEvidenceSummary}}

**Artifact:** [{{artifactLinkLabel}}]({{artifactLink}})

{{artifactSpecificContent}}

</details>

# Checklists

<details>
<summary>Checklists</summary>

<!-- Keep one status per row and fill Details when relevant. Omit fully inapplicable subsections. Under Checklists, add one bullet per skip: exact subsection name and reason. Keep unknown categories. -->

## Main Workflows

| **Item** | **Applicable** | **Details** |
|---|---|---|
| VPG Workflows | {{applicable / not applicable}} |  |
| VRA Workflows | {{applicable / not applicable}} |  |
| Undo | {{applicable / not applicable}} |  |

## Interfaces & Operations

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Alerts / Events / Tasks | {{applicable / not applicable}} |  |
| API | {{applicable / not applicable}} |  |

## Resiliency

| **Item** | **Applicable** | **Details** |
|---|---|---|
| ZVM Restart | {{applicable / not applicable}} |  |
| VRA Restart | {{applicable / not applicable}} |  |
| Network Disconnections | {{applicable / not applicable}} |  |
| Locking, Synchronization | {{applicable / not applicable}} |  |

## Supportability

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Analytics (CallHome, Transmitter, Google Analytics) | {{applicable / not applicable}} |  |
| Tweaks | {{applicable / not applicable}} |  |
| Log Collection | {{applicable / not applicable}} |  |
| Log Parser | {{applicable / not applicable}} |  |

## Security

| **Item** | **Applicable** | **Details** |
|---|---|---|
| STRIDE analysis, Passwords, Data Validations | {{applicable / not applicable}} |  |
| Authentication, Authorization | {{applicable / not applicable}} |  |
| New endpoints created and their security features | {{applicable / not applicable}} |  |
| Used unauthenticated endpoints | {{applicable / not applicable}} |  |
| Used unencrypted endpoints | {{applicable / not applicable}} |  |
| New server endpoints | {{applicable / not applicable}} |  |
| New secrets (incl. new places for existing secrets) | {{applicable / not applicable}} |  |
| FIPS compliance | {{applicable / not applicable}} |  |

## Containers \\ Appliance Changes

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Was new container added? [New Container Checklist](https://site.atlassian.net/wiki/spaces/ZA/pages/2241921025) | {{applicable / not applicable}} |  |
| New container expected resources (storage, CPU, Memory) | {{applicable / not applicable}} |  |
| Any other appliance related changes | {{applicable / not applicable}} |  |

## 3rd Party & Open Source Review & Deliverables

<!-- New third-party resources and relevant OSS, including previously OSRB-approved. May omit default Microsoft/.NET NuGets. -->

| **Component** | **Version** | **License** | **URL** | **Usage** |
|---|---|---|---|---|
|  |  |  |  |  |

## External Deliverables Change

<!-- State applicable deliverables, updates, acknowledgment and handoff. -->

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Requires Change to Documentation? | {{applicable / not applicable}} |  |
| Requires or affects Swagger? Was this executed? | {{applicable / not applicable}} |  |
| New Permissions or change in policies? | {{applicable / not applicable}} |  |
| Involves scripts or anything that isn't part of the binaries of the application? | {{applicable / not applicable}} |  |

</details>
````

<!-- adf:ignore:start -->

# Source Material

<!-- One row per consumed source. Repo-relative path or canonical issue URL. Update matching rows. No inferred legacy provenance. -->

| **Source** | **Kind** | **Contribution** |
|---|---|---|
| {{canonicalSource}} | {{sourceKind \| Spec / GitHub issue / Wayfinder map / Wayfinder decision / Wayfinder evidence / Grill conversation}} | {{consumedEvidence}} |

<!-- adf:ignore:end -->
