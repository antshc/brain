# TEST matrix example: e-commerce checkout

Use for one observable checkout flow per row.

## Run

<details>
<summary>Expand</summary>

| Field | Value |
|---|---|
| Feature / version | `SHOP-1042: Complete checkout (cart-validation, payment, order-create)` |
| User story / Epic IDs | `SHOP-1042` |
| Target / environment | `Checkout service / https://staging.shop.example / staging / 2026.12.18.1` |
| Surface / deployable | `GUI + API / storefront, checkout API, payment adapter` |
| Run / evidence | `checkout-001 / .artifacts/test-runs/checkout-001/` |

</details>

## Prerequisites

<details>
<summary>Expand</summary>

| Category | Required state |
|---|---|
| Configuration | `feature.checkout-v2=true` in staging; original `false`; feature service restores the original value after the run. Payment provider stays in sandbox mode. |
| Test data | User `buyer-1042`; cart with one in-stock SKU `SKU-42`; address; sandbox payment token; coupon `SAVE10`; out-of-stock SKU `SKU-00`; unique order key. All state is run-owned and deletable. |

</details>

## Acceptance criteria

<details>
<summary>Expand</summary>

| User story | AC ID | Criterion |
|---|---|---|
| `SHOP-1042` | AC01 | The User can submit a valid cart and see the created order. |
| `SHOP-1042` | AC02 | The system creates one order and one successful payment for a valid checkout. |
| `SHOP-1042` | AC03 | The system creates no order and no payment when inventory or payment fails. |
| `SHOP-1042` | AC04 | A repeated request with the same order key returns the original order. |

</details>

## Cases

| ID | User story / AC IDs | Scenario | Driver | Act | Expected | Result / Observed |
|---|---|---|---|---|---|---|
| T01 | `SHOP-1042 / AC01, AC02` | The signed-in buyer has one in-stock SKU, a valid address, and a sandbox payment token. | `GUI` | Complete checkout with coupon `SAVE10` | Confirmation shows one order and the successful discounted payment | `NOT RUN / pending run` |
| T02 | `SHOP-1042 / AC03` | The cart contains out-of-stock SKU `SKU-00`. | `API` | Submit checkout | `409`; no order, reservation, or payment is created | `NOT RUN / pending run` |
| T03 | `SHOP-1042 / AC03` | The cart is valid and the sandbox provider returns a declined payment. | `API` | Submit checkout | `402`; no order or successful payment is created | `NOT RUN / pending run` |
| T04 | `SHOP-1042 / AC04` | The same valid checkout was submitted once with one order key. | `API` | Submit the same request again | The original order is returned; no duplicate order or payment is created | `NOT RUN / pending run` |

Fill `Result / Observed` from the run.

## Close

<details>
<summary>Expand</summary>

| Check | Result |
|---|---|
| Required proofs captured | `<yes/no; gap>` |
| Original configuration restored | `<yes/no>` |
| Run-owned orders, payments, carts, and reservations removed | `<yes/no>` |
| Residual risk | `<none or exact gap>` |

</details>

## Sub-features

<details>
<summary>Expand</summary>

Selected in execution order: `cart-validation`, `payment`, `order-create`.

Project inventory: `product/features/checkout.md`.

</details>
