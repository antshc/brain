# Requirements

Normalize authored story outcomes, task acceptance criteria, Bug expected behavior and definition of fixed, Spec/HLD behavioral requirements and TOI required-behavior statements.

## Protected content

Preserve authoritative verbatim text, identifiers, implementation scope, structural relocation constraints, reproduction, actual observations, HLD decisions and responsibilities, contracts, evidence and TOI implemented behavior. Report implementation leaks in protected sources as conflicts. Never invent requirements, constraints, facts or outcomes.

## The rule

Name a **behavior and entity**: what the system does and the actor's outcome, never its implementation (widget, screen, table, endpoint, flag, access role). Apply to behavioral **capability titles**, **feature descriptions**, **functional slice descriptions**, **stakeholder requirements**, **functional requirements**, **business rules**, **edge cases**, **acceptance criteria**, behavioral constraints, authored **story titles**, **Bug expected behavior** and **definition of fixed**. In work items, supplied Feature and slice descriptions remain domain context; preserve supplied source fields verbatim.

Story Acceptance Criteria and Bug Expected Results **MUST** start with the behavior/entity or condition, never a generated shared lead-in. Do not generate `The system`, `The application`, `The service` or `It must`; preserve protected caller wording when the source requires that exact text.

## Preserve requirement structure

Keep this requirement structure intact while normalizing:

- A **Stakeholder requirement** states the desired outcome: *An administrator can control session lifetime.*
- A **Functional requirement** states the required system behavior: *The system lets an administrator configure session lifetime.*
- A **Business rule** states the governing constraint: *Session lifetime must be from one hour through 30 days.*
- An **Edge case** states a boundary, unusual, failure, or exceptional scenario: *A configured session lifetime is zero, absent, expired, or changes while sessions are active.*
- An **Acceptance criterion** states observable proof: *When the administrator configures a session lifetime of zero, the system rejects it and explains the validation failure.*

Normalize each item at its existing level: preserve scope and hierarchy. Do not turn rules/edge cases into criteria, collapse criteria into requirements, or add implementation details to make criteria observable.

## Preserve the hierarchy

- Stakeholder requirements decompose into Functional requirements. Business rules constrain them, Edge cases qualify them, and criteria prove them.
- Features realize Capabilities and are implemented through Functional slices. Functional requirements specify slices. User stories deliver slice work.

- A **Deployable** is an independently runnable or deployed production unit.
- A **Capability** is a stable, coarse-grained system ability. A Capability may be realized by multiple Features, and a Feature may contribute to multiple Capabilities.
- A **Feature** is a user-meaningful product behavior that delivers all or part of a capability.
- A **Functional slice** is an end-to-end implementation of one distinct behavior or outcome within one deployable; connected deployables own related slices linked by contracts.
- A **User story** is an atomic, testable unit of planned work that advances one Functional slice and traces to the Functional requirements and Acceptance criteria it addresses.

Do not replace a defined **Feature** or **Functional slice** with a generic capability, requirement, or story. Their names are domain terms when supplied by the glossary; scrub only leaked artifacts within their descriptions.

## The domain glossary exception

Use supplied **domain glossary** terms verbatim for entities, states and behaviors, even when they resemble artifacts. Every glossary-defined term is allowed domain language: do not de-reference it. Scrub terms absent from the glossary with the swap test and Term swaps.

## The swap test

Test every line: would a UI or technology swap force a reword?

- *Store the soft-delete flag* → *Keep the deleted item recoverable for its retention window*.

## The de-referencing move

Raise artifacts **one level** to the behavior they enable; keep implementation in design:

1. Find the artifact term (a screen, column, endpoint, status flag, worker, access role).
2. Ask what the actor actually gets from it — what they perceive, can do, or are told.
3. Rewrite the statement as that behavior + entity; drop the artifact.

## Output

Return text with every leak corrected, preserving structure, levels and relationships. Add a short correction note (each leaked term → behavior); no leaks → say so.

## Term swaps

Use as wording prompts. Preserve source facts, limits and uncertainty. A bounded retry stays bounded.

### UI / presentation

| Leaked artifact | Behavior to state instead |
|---|---|
| badge / banner in the header | let the user see the current count or status at a glance |
| dropdown / picker | let the user choose from the allowed options |
| grid / table / list view | let the user review the set of items |
| modal / dialog | prompt the user to confirm or supply the missing input |
| tab / page / screen | give the user access to the behavior (name the behavior, not the placement) |

### Persistence / data

| Leaked artifact | Behavior to state instead |
|---|---|
| column / field | keep … recorded so a later read returns the same value |
| record / row / document | describe what persists and across which supported events |
| serialized blob / metadata blob | keep … attached to the operation it describes |
| TTL / `ExpiresAt` / expiry column | let finished … drop out automatically once they no longer matter |
| table / DynamoDB / repository | describe what stays available and the supported durability boundary |
| null / missing value | treat an absent … as "the user gave no value" |

### API / protocol

| Leaked artifact | Behavior to state instead |
|---|---|
| endpoint / route / URL | let the client ask the system to … |
| GET / POST / PUT / DELETE | let the client read / start / change / remove a … |
| request body / payload | let the client hand the system the … it needs to do the work |
| response field / JSON key | tell the client the resulting … |
| query parameter / filter | let the client narrow the results down to … |
| status code / HTTP error | tell the client whether … worked, or why it failed |
| identifier in response | give the client a handle to come back to the same … later |

### Domain-state / enum

| Leaked artifact | Behavior to state instead |
|---|---|
| status / state enum value | let the user see which phase a … has reached |
| boolean flag (e.g. `isDismissed`) | let the user tell an active … from one already handled |
| derived / computed state | surface to the user that a … now needs their action |
| level / severity value | let the user judge how urgent a … is |
| completion / outcome value | tell the user how a … ended — success or failure |

### Process / infrastructure

| Leaked artifact | Behavior to state instead |
|---|---|
| background service / worker | get … done for the user without them waiting |
| queue / job / task record | describe the job outcome and any supported ordering guarantee |
| retry / backoff | describe the supported retry behavior, including any limit or final failure |
| lock / mutex | stop two … from clashing when they run at once |
| cache | give the user … back fast |
| scheduled run / cron | do … for the user at the right time, unprompted |
| usage report / CallHome / metering | account for each customer's usage of … so they can be billed |
| license / entitlement type | let the user unlock the … they have paid for |

### Access / identity

| Leaked artifact | Behavior to state instead |
|---|---|
| access role / permission | let only authorized actors perform the behavior |
| grant / delegated access | let the owner give another party controlled access |
| account / tenant scope | keep each owner's data separate from every other owner's |

## Verb → component hints

Map behavior verbs to the component types they imply, so design can pick up where the requirement stops:

`persist → repository/accessor · validate → validator · create → provisioner · external API → client/gateway · emit alert → alert service · process async → worker · expose API → controller`
