# Prototype examples

Example prompts that should trigger Prototype, grouped by route. A prototype answers a design question with a runnable artifact or scoped verification. Adversarial review belongs to Challenge; source-only tracing belongs to Research.

## Logic

- Prototype the order lifecycle state machine so the PM can click through cancel-after-ship.
- Does this retry-budget reducer feel right when two failures arrive at once?
- Build a quick driver for the proposed quota data shape and walk the over-limit case.

## Code

- Compare interface options for the pricing module before we refactor it.
- Deepen the alert-dispatch cluster; show me three seams.
- Challenge broke the `IVolumeAttacher` contract; prototype replacement interfaces.

## UI

- Show me UI variants for the settings page.
- Prototype three layouts for the recovery dashboard header.

## Cloud

- Prototype how we would call S3 multipart upload from the uploader service.
- Show me what Azure Resource Graph returns for our VM tag query, in a throwaway console app.
- Extend the existing EBS snapshot integration test to try the copy-with-KMS path.

## Verify

- Reproduce the race between cache eviction and an active reader using a focused probe.
- Verify whether the proposed lock prevents the reproduced failure under the same conditions.
