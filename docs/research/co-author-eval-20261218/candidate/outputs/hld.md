# Prepare the selected order for export

<details>
<summary>Reviewers</summary>

| **Role** | **Name** |
|---|---|
| Author (Feature Lead) | Pending |
| Reviewers (Architect \ TL) | Pending |
| PO | Pending |
</details>

<!-- adf:toc -->

# Problem Statement and Goals

An agent needs to retrieve the existing export for a selected order. The Export Service must authorize the agent before returning the export.

# Glossary and Abbreviations

<details>
<summary>Glossary and Abbreviations</summary>

| **Term** | **Description** |
|---|---|
| Agent | The caller that requests an order export. |
| Export | The existing export prepared for the selected order. |
| Export Service | The deployable that authorizes the agent and returns the export. |

</details>

# Requirements

<details>
<summary>Requirements</summary>

<!-- adf:wide-table -->
| **#** | **Requirement** | **Priority** | **Details** | **Source** |
|---|---|---|---|---|
| 1 | An agent can retrieve the existing export for a selected order. | Pending |  | Pending |
| 1.1 | *The Export Service authorizes the agent before returning the existing export.* | Pending | • Reuse the existing authorizer.<br>• Unauthorized-agent handling is not yet specified. | Pending |

</details>

# Assumptions and Limitations

- The export already exists when the Export Service receives the request.
- No material risk has been identified.
- Other design details are not yet specified.

# Out of Scope

- Creating or modifying export contracts or schemas.
- Retry behavior.
- Undo behavior.

# Solution Overview

The Export Service owns one functional slice: prepare the selected order for export. It authorizes the requesting agent with the existing authorizer and returns the existing export. The change introduces no contracts or schema changes.

## Use cases

- **Retrieve an order export**: An authorized agent requests and receives the existing export for the selected order.

## Prepare the selected order for export

<details>
<summary>Prepare the selected order for export</summary>

```mermaid
sequenceDiagram
    actor UI
    participant ES as Export Service
    UI->>ES: Request export
    ES-->>UI: Return export
```

</details>

**Decisions**

- **Reuse the existing authorizer**: The Export Service must authorize the requesting agent. It uses the existing authorizer and introduces no permissions change.
- **Preserve existing contracts and schemas**: The slice returns the existing export. It introduces no contract or schema changes.

# Testing Guidelines

<details>
<summary>Testing Guidelines</summary>

## Testing by Dev

Verify that an authorized agent receives the existing export for the selected order and that an unauthorized agent does not receive the export. Additional unit, integration, and end-to-end coverage is not yet specified.

## QA Testing Focus Areas

Verify export retrieval and regression coverage for the existing authorization behavior. Additional QA focus areas are not yet specified.

## Scale

No Initiative-specific scale requirements or thresholds are specified.

</details>

# Rollout Considerations

<details>
<summary>Rollout Considerations</summary>

## Feature Flag

Not yet specified.

## Backward Compatibility

No contract or schema changes are introduced. Previous-version testing is not yet specified.

## Upgrade Considerations

No schema changes or removed components are planned. Other upgrade effects are not yet specified.

## Platform not yet specified - Public Cloud Cost Estimation

Not yet specified.

</details>

# Open Questions

<details>
<summary>Open Questions</summary>

| **Question** | **Answer** |
|---|---|

</details>

# Detailed Design

No detailed-design artifacts apply because the slice introduces no contract, schema, visual, prototype, research, or low-level diagram changes.

# Checklists

<details>
<summary>Checklists</summary>

- **Main Workflows**: Not applicable because the slice introduces no VPG workflows or undo behavior.
- **Security**: Not applicable because the Export Service reuses the existing authorizer and introduces no permissions change.

## Interfaces & Operations

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Alerts / Events / Tasks | Not applicable | No alerts, events, or tasks are introduced. |
| API | Not applicable | No contracts or schemas change. |

## Resiliency

| **Item** | **Applicable** | **Details** |
|---|---|---|
| ZVM Restart | Unknown | Not yet specified. |
| VRA Restart | Unknown | Not yet specified. |
| Network Disconnections | Unknown | Not yet specified. |
| Locking, Synchronization | Unknown | Not yet specified. |

## Supportability

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Analytics (CallHome, Transmitter, Google Analytics) | Not applicable | No analytics changes are introduced. |
| Tweaks | Not applicable | No tweaks are introduced. |
| Log Collection | Not applicable | No log-collection changes are introduced. |
| Log Parser | Not applicable | No log-parser changes are introduced. |

## Containers \\ Appliance Changes

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Was new container added? [New Container Checklist](https://site.atlassian.net/wiki/spaces/ZA/pages/2241921025) | Unknown | Not yet specified. |
| New container expected resources (storage, CPU, Memory) | Unknown | Not yet specified. |
| Any other appliance related changes | Unknown | Not yet specified. |

## 3rd Party & Open Source Review & Deliverables

| **Component** | **Version** | **License** | **URL** | **Usage** |
|---|---|---|---|---|
| Unknown | Unknown | Unknown | Unknown | Not yet specified. |

## External Deliverables Change

| **Item** | **Applicable** | **Details** |
|---|---|---|
| Requires Change to Documentation? | Unknown | Not yet specified. |
| Requires or affects Swagger? Was this executed? | Unknown | Not yet specified. |
| New Permissions or change in policies? | Not applicable | The existing authorizer and permissions are unchanged. |
| Involves scripts or anything that isn't part of the binaries of the application? | Unknown | Not yet specified. |

</details>

<!-- adf:ignore:start -->

# Source Material

| **Source** | **Kind** | **Contribution** |
|---|---|---|
<!-- adf:ignore:end -->