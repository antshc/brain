# TEST matrix plan example: e-commerce checkout

Illustrative plan. Assume a unit and API integration suite, API and GUI feature maps and a documented rollout procedure cover these criteria.

## Run

<details>
<summary>Expand</summary>

| Field | Value |
|---|---|
| Feature / scope | `SHOP-1042: Complete checkout (rollout, cart-validation, pricing, order-create, payment)` |
| User story / Epic IDs | `SHOP-1042` |
| Surface / deployable | Checkout domain, checkout API, storefront, payment adapter |
| Planned evidence root | `.artifacts/test-runs/<run-id>/` |
| Default report path | `ecommerce-checkout-matrix-run-checkout-001.md` |

</details>

## Prerequisites

<details>
<summary>Expand</summary>

| Category | Required state |
|---|---|
| Configuration | Checkout v2 enabled for feature scenarios; rollout starts with v2 disabled. Restore the original feature flag after the run. Use the sandbox payment provider. |
| Test data | Buyer with valid address and payment token; run-owned cart and unique order key; 2 in-stock products at $50 each; 10% discount. Framework owns local fixtures; run owns runtime state and cleanup. |

</details>

## Acceptance criteria

<details>
<summary>Expand</summary>

| User story | AC ID | Criterion |
|---|---|---|
| `SHOP-1042` | AC01 | Empty carts are rejected. |
| `SHOP-1042` | AC02 | The checkout total includes the discount. |
| `SHOP-1042` | AC03 | A valid checkout creates an order. |
| `SHOP-1042` | AC04 | Repeating checkout with the same order key does not duplicate payment. |
| `SHOP-1042` | AC05 | The customer sees the order confirmation after checkout. |
| `SHOP-1042` | AC06 | The checkout v2 rollout enables the new checkout on the deployed service. |

</details>

## Cases

| ID | User story / AC IDs | Scenario | Driver | Act | Expected |
|---|---|---|---|---|---|
| T01 | `SHOP-1042 / AC06` | Checkout v2 is disabled on the deployed service. | `Rollout` | Roll out checkout v2 | V2 is enabled and available on the deployed service |
| T02 | `SHOP-1042 / AC01` | Cart contains 0 products. | `Unit` | Validate cart | Cart rejected |
| T03 | `SHOP-1042 / AC02` | Cart contains 2 products priced at $50 each with a 10% discount. | `Unit` | Calculate checkout total | Total is $90 |
| T04 | `SHOP-1042 / AC03` | Customer has a valid cart, address and sandbox payment method. | `API integration` | Submit checkout | One order created |
| T05 | `SHOP-1042 / AC04` | A $100 checkout already succeeded for an order key. | `API E2E` | Submit checkout again with the same order key | Original order returned; no duplicate payment |
| T06 | `SHOP-1042 / AC05` | Customer has a valid cart and payment method. | `GUI E2E` | Complete checkout | Confirmation displays the order number |

T03 represents one concrete parameterized test case. T05 and T06 describe feature-map scenarios in plain English; execution resolves their obligation IDs and records them in the run report.

## Close

<details>
<summary>Expand</summary>

| Check | Required run outcome |
|---|---|
| Required proofs captured | Selected test results, deployed v2 availability, order and payment read-back, confirmation screen |
| Original configuration restored | Original checkout v2 flag and rollout configuration restored |
| Run-owned test state removed | Local fixtures torn down; exact owned runtime IDs absent |
| Residual risk | None for the illustrative criteria |

</details>

## Sub-features

<details>
<summary>Expand</summary>

Selected in execution order: `rollout`, `cart-validation`, `pricing`, `order-create`, `payment`.

Project inventory: `product/features/checkout.md`.

</details>
