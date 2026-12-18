**Export one selected order**

## Problem Statement

Support agents need to save a selected order for support work.

## Solution

Allow an authorized support agent to export and save one selected order unless it has been deleted.

## Requirements

### 1. A support agent can save the selected order

<details>
<summary>1. A support agent can save the selected order</summary>

**Functional Requirements:**

1. Export one selected order for the support agent to save.

**Business Rules:**

1. If a support agent is not authorized to export orders, the export is denied.

**Edge Cases:**

1. The selected order has been deleted → Reject the export and produce no exported order.

</details>

## Implementation Decisions

- No architecture changes are in scope.

## Testing Decisions

- Verify that an authorized support agent can export and save the selected order.
- Verify that an unauthorized support agent cannot export the selected order and receives no exported order.
- Verify that a deleted order cannot be exported and produces no exported order.

## Out of Scope

- API, database, resource and GUI contract changes.
- Architecture changes.
- Billing.