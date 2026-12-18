# TOI: Selected order export

> **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field).
> Not formal training. Consumed by teams to build formal training, documentation, lab activities, etc.

| Field | Value |
|---|---|
| Feature / topic | Selected order export |
| Product / component | Orders page |
| Version / release | 3.2 |
| Owner / presenter | Unknown |
| Related epic / Jira | Unknown |
| Design doc | Unknown |
| Demo / recording | Unknown |
| Date | 2026-12-18 |

<!-- adf:toc -->

## Overview

Selected order export lets Support export one selected order. The download completes on the **Orders** page.

## Motivation

The available evidence does not state the customer problem or measured benefit.

- Problem: Unknown
- Benefit / measured result: Unknown

## Prerequisites

### Permissions / roles

| Account / scope | Permission | Purpose |
|---|---|---|
| Signed-in agent | Export access | Export the selected order |

### Other requirements

- The order must exist.
- The agent must be signed in.

## How does it work?

A signed-in agent selects an existing order and starts the export. The system checks export access and downloads the order export.

### GUI

#### Export one selected order

The agent exports one existing order from the **Orders** page. The download completes on the same page.

The available evidence does not identify the export control or its exact title.

### Artifact structure

The source delegates artifact creation to the order. It does not define the filename, format, or contents.

### Normal path vs. fallback

- Normal: The system creates and returns the selected order export.
- Fallback: If the agent does not have export access, the system writes `EXPORT_DENIED` and returns no export.

## ⚠️ Limitations

- The available evidence covers only one selected order.
- Bulk export behavior is unknown.
- The user-visible response for denied export access is unknown.
- The export filename, format, and contents are unknown.

## Troubleshooting

### Verify the feature is working

1. Confirm that the order exists.
2. Confirm that the agent is signed in.
3. Confirm that the agent has export access.
4. Export one selected order from the **Orders** page.
5. Verify that the download completes.

### The download does not start

- Likely cause: The agent does not have export access.
- Where to look: Search the process output for `EXPORT_DENIED`.
- Fix / action: Give the agent export access, then retry the export.

### No denial message appears

- Likely cause: The available source records only the process output.
- Where to look: Check whether the process output contains `EXPORT_DENIED`.
- Fix / action: Escalate if the agent has export access and the download still does not complete.

## FAQ / Open questions

- Can an agent export more than one order? — Open: Confirm bulk export behavior. Owner: product team.
- What control starts the export? — Open: Confirm the exact control title and click sequence. Owner: product team.
- What does the export contain? — Open: Confirm the filename, format, and fields. Owner: engineering.
- What does the agent see when access is denied? — Open: Confirm the user-visible message. Owner: product team.
- How is the feature deployed? — Open: Confirm the deployable and release process. Owner: engineering.
- Why was the feature developed? — Open: Confirm the customer problem and expected benefit. Owner: product team.