TL;DR: [PAY-42]

- Persist idempotency keys so retries survive restarts.

<details>
<summary>Verification</summary>

- Integration: payment retry — passed.
- API: duplicate rejection — passed.
- Upgrade: history retained — failed.

</details>