# TEST matrix plan example: e-commerce checkout

Plan only. Use for one observable checkout flow per row.

## Run

<details>
<summary>Expand</summary>

| Field | Value |
|---|---|
| Feature / scope | `SHOP-1042: Complete checkout (cart-validation, payment, order-create)` |
| User story / Epic IDs | `SHOP-1042` |
| Surface / deployable | `GUI + API / storefront, checkout API, payment adapter` |
| Planned evidence root | `.artifacts/test-runs/<run-id>/` |
| Default report path | `ecommerce-checkout-matrix-run-checkout-001.md` |

Keep this plan reusable across environments and builds. Record the actual host, URL or IP, environment, version, and build in the run report.

</details>

## Prerequisites

<details>
<summary>Expand</summary>

| Category | Required state |
|---|---|
| Configuration | `feature.checkout-v2=true`; original `false`; feature service restores the original value after the run. Payment provider stays in sandbox mode. |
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

| ID | User story / AC IDs | Scenario | Driver | Act | Expected |
|---|---|---|---|---|---|
| T01 | `SHOP-1042 / AC01, AC02` | The signed-in buyer has one in-stock SKU, a valid address, and a sandbox payment token. | `GUI` | Complete checkout with coupon `SAVE10` | Confirmation shows one order and the successful discounted payment |
| T02 | `SHOP-1042 / AC03` | The cart contains out-of-stock SKU `SKU-00`. | `API` | Submit checkout | `409`; no order, reservation, or payment is created |
| T03 | `SHOP-1042 / AC03` | The cart is valid and the sandbox provider returns a declined payment. | `API` | Submit checkout | `402`; no order or successful payment is created |
| T04 | `SHOP-1042 / AC04` | The same valid checkout was submitted once with one order key. | `API` | Submit the same request again | The original order is returned; no duplicate order or payment is created |

## Close

<details>
<summary>Expand</summary>

| Check | Required run outcome |
|---|---|
| Required proofs captured | Checkout response, order, payment and duplicate-request proof for each planned case |
| Original configuration restored | `feature.checkout-v2=false` |
| Run-owned orders, payments, carts, and reservations removed | All exact owned IDs absent |
| Residual risk | `<none or exact gap>` |

</details>

## Sub-features

<details>
<summary>Expand</summary>

Selected in execution order: `cart-validation`, `payment`, `order-create`.

Project inventory: `product/features/checkout.md`.

</details>
