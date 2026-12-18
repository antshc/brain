## Problem Statement

Support agents need to save one selected order.

## Solution

Allow an authorized support agent to export one selected order unless the order has been deleted.

## Requirements

### 1. A support agent can save the selected order

<details>
<summary>1. A support agent can save the selected order</summary>

**Functional Requirements:**

1. *Export the one order selected by the support agent.*

**Business Rules:**

1. *If an agent is not authorized to export orders, the selected order is not exported.*

**Edge Cases:**

1. *The selected order has been deleted → The order is not exported.*

</details>

## Testing Decisions

- Verify that an authorized support agent can export one selected order.
- Verify that an unauthorized agent cannot export a selected order.
- Verify that a deleted order cannot be exported.

## Out of Scope

- Contract changes
- Architecture changes
- Billing