# Prepare the selected order for export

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

An agent needs the existing export for a selected order. The Export Service must authorize the agent before returning the export.

# Glossary and Abbreviations

<details>
<summary>Glossary and Abbreviations</summary>

| **Term** | **Description** |
|---|---|
| Export Service | The deployable that authorizes the agent and returns the selected order's existing export. |

</details>

# Requirements

<details>
<summary>Requirements</summary>

<!-- adf:wide-table -->
| **#** | **Requirement** | **Priority** | **Details** | **Source** |
|---|---|---|---|---|
| 1 | An agent can prepare a selected order for export. | Unknown |  | Unknown |
| 1.1 | *The system authorizes the agent before returning the selected order's existing export.* | Unknown | • The system reuses the existing authorizer.<br>• The behavior when authorization fails is unknown. | Unknown |

</details>

# Assumptions and Limitations

- The selected order already has an export.
- The existing authorizer can authorize the agent.
- The solution adds no contracts or schema.
- No material risk has been identified.

# Out of Scope

- Retry behavior.
- Undo behavior.

# Solution Overview

The Export Service owns the functional slice. It receives an export request from the UI, authorizes the agent with the existing authorizer and returns the selected order's existing export. The solution adds no deployables, contracts or schema.

## Use cases

- **Prepare an order for export**: An authorized agent requests and receives the existing export for a selected order.

## Prepare the selected order for export

<details>
<summary>Prepare the selected order for export</summary>

```mermaid
sequenceDiagram
    actor UI
    participant ExportService as Export Service
    UI->>ExportService: Request export
    ExportService-->>UI: Return export
```

</details>

**Decisions**

- **Reuse the existing authorizer**: The Export Service must authorize the agent before returning an export. It uses the existing authorizer and introduces no permissions change, avoiding a separate authorization mechanism.

# Testing Guidelines

<details>
<summary>Testing Guidelines</summary>

## Testing by Dev

Verify that the Export Service uses the existing authorizer before returning the selected order's existing export. Further unit, integration and end-to-end coverage is unknown.

## QA Testing Focus Areas

Verify that an authorized agent receives the existing export for the selected order. The expected result when authorization fails and other regression areas are unknown.

## Scale

Scale scenarios, thresholds and regression requirements are unknown.

</details>

# Rollout Considerations

<details>
<summary>Rollout Considerations</summary>

## Feature Flag

Unknown.

## Backward Compatibility

The solution changes no contracts or schema. Other compatibility considerations are unknown.

## Upgrade Considerations

The solution requires no schema migration. Other upgrade considerations are unknown.

## Platform - Public Cloud Cost Estimation

Unknown.

</details>

# Open Questions

<details>
<summary>Open Questions</summary>

| **Question** | **Answer** |
|---|---|

</details>

# Checklists

<details>
<summary>Checklists</summary>

## Main Workflows

| **Item** | **Applicable** | **Details** |
|---|---|---|
| VPG Workflows | not applicable | No VPG workflow changes. |
| VRA Workflows | not applicable | Main Workflows are outside this design. |
| Undo | not applicable | Undo is outside scope. |

## Interfaces & Operations

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Alerts / Events / Tasks | Unknown | The subsection is affected, but the impact is not specified. |
| API | applicable | The UI requests an export from the Export Service. The existing contract is unchanged. |

## Resiliency

| **Item** | **Applicable** | **Details** |
|---|---|---|
| ZVM Restart | Unknown | |
| VRA Restart | Unknown | |
| Network Disconnections | Unknown | |
| Locking, Synchronization | Unknown | |

## Supportability

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Analytics (CallHome, Transmitter, Google Analytics) | Unknown | The subsection is affected, but the impact is not specified. |
| Tweaks | Unknown | The subsection is affected, but the impact is not specified. |
| Log Collection | Unknown | The subsection is affected, but the impact is not specified. |
| Log Parser | Unknown | The subsection is affected, but the impact is not specified. |

## Security

| **Item** | **Applicable** | **Details** |
|---|---|---|
| STRIDE analysis, Passwords, Data Validations | not applicable | No security behavior changes. |
| Authentication, Authorization | not applicable | The Export Service reuses the existing authorizer and adds no permissions. |
| New endpoints created and their security features | not applicable | No new contracts. |
| Used unauthenticated endpoints | not applicable | |
| Used unencrypted endpoints | not applicable | |
| New server endpoints | not applicable | No new contracts. |
| New secrets (incl. new places for existing secrets) | not applicable | |
| FIPS compliance | not applicable | No security behavior changes. |

## Containers \ Appliance Changes

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Was new container added? [New Container Checklist](https://site.atlassian.net/wiki/spaces/ZA/pages/2241921025) | Unknown | |
| New container expected resources (storage, CPU, Memory) | Unknown | |
| Any other appliance related changes | Unknown | |

## 3rd Party & Open Source Review & Deliverables

| **Component** | **Version** | **License** | **URL** | **Usage** |
|---|---|---|---|---|
| Unknown | Unknown | Unknown | Unknown | Unknown |

## External Deliverables Change

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Requires Change to Documentation? | Unknown | |
| Requires or affects Swagger? Was this executed? | Unknown | No contract changes are planned. |
| New Permissions or change in policies? | not applicable | The existing authorizer is reused without a permissions change. |
| Involves scripts or anything that isn't part of the binaries of the application? | Unknown | |

</details>

<!-- adf:ignore:start -->

# Source Material

| **Source** | **Kind** | **Contribution** |
|---|---|---|
| Current conversation | Grill conversation | Resolved the functional slice, deployable ownership, authorization choice, scope, diagram flow, checklist impact and material-risk assessment. |

<!-- adf:ignore:end -->