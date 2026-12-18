# TOI: Selected order export

> **Transfer of Information (TOI)** — engineering hands a new product, feature, or topic to technical teams (Support, QA, Docs, Training, Field).
> Not formal training. Consumed by teams to build formal training, documentation, lab activities, etc.

| Field | Value |
|---|---|
| Feature / topic | Selected order export |
| Product / component | Unknown |
| Version / release | 3.2 |
| Owner / presenter | Unknown |
| Related epic / Jira | Unknown |
| Design doc | Unknown |
| Demo / recording | Unknown |
| Date | 2026-12-18 |

<!-- adf:toc -->

## Overview

Selected order export lets Support export one selected order. The download completes on the Orders page.

## Motivation

The feature provides a one-order export workflow for Support. The available sources do not specify measured benefits or an external driver.

## Prerequisites

- An order exists.
- The agent is signed in.
- The agent has export permission.

## How does it work?

An agent requests an export for an order. The system checks the agent's export permission before it starts the order export.

If the agent has permission, the system runs the order export and returns its result. If the agent does not have permission, the system writes `EXPORT_DENIED` and returns no result.

### GUI

#### Export one selected order

On the Orders page, the agent selects an existing order and starts the export. The expected result is a completed download on the Orders page.

### Normal path vs. fallback

- Normal: The system runs the order export and returns its result.
- Permission denied: The system writes `EXPORT_DENIED`, returns `None`, and does not run the order export.

## Limitations

- The feature exports one selected order.
- An agent without export permission cannot export the order.
- The available sources do not define the downloaded file's name, format, or contents.

## Troubleshooting

### The export is denied

The agent might not have export permission. Confirm the agent's permission before retrying the export.

The denied path was verified locally with this command:

```console
python -c "from export import export_order; Agent=type('Agent',(),{'can_export':False}); Order=type('Order',(),{'export':lambda self:'download'}); print('RESULT=' + repr(export_order(Agent(), Order())))"
```

Expected and verified output:

```text
EXPORT_DENIED
RESULT=None
```

Escalate to DEV if the agent has the expected permission but the export remains denied.

### Verify the allowed export path

The allowed path was verified locally with an exporter stand-in:

```console
python -c "from export import export_order; Agent=type('Agent',(),{'can_export':True}); Order=type('Order',(),{'export':lambda self:'download'}); print('RESULT=' + repr(export_order(Agent(), Order())))"
```

Expected and verified output:

```text
RESULT='download'
```

This result confirms that the allowed path returns the order export result. It does not verify the production file format or browser download.

## FAQ / Open questions

- Open: What product or component contains the Orders page? — owner: DEV
- Open: What are the exact export control and user-visible permission error labels? — owner: Product team
- Open: What filename, format, and contents does the download use? — owner: DEV
- Open: What happens if the underlying order export fails? — owner: DEV
- Open: Does the feature provide a REST API or another client? — owner: DEV
- Open: Which logs confirm a successful production export? — owner: DEV
- Open: How is release 3.2 installed or upgraded? — owner: Release engineering