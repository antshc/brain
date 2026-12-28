# Review objectives

Catalog for the orchestrator's objective selection and the reviewers' investigation. Objectives state what to detect, not how. Apply relevant engineering principles and domain knowledge; add rules only where a recurring detection gap is demonstrated.

Challenge implementation decisions and their assumptions. Existing patterns are not proof of correctness.

## Catalog

| Objective | Detect |
|---|---|
| `correctness` | Behavioral defects, broken invariants, regressions, compatibility breaks (public interfaces, persisted/serialized formats, defaults, migrations, mixed versions, DI/config activation) and missing requirements. |
| `design` | Misplaced responsibilities, abstractions, dependencies and avoidable complexity. Seek simpler solutions and reuse of existing capabilities. |
| `reliability` | Failure modes, concurrency, cancellation, resource ownership, retries/idempotency, timeouts, and demonstrated performance or work-amplification regressions. |
| `security` | Trust boundaries, authentication/authorization, input validation, secrets and sensitive-data exposure. |
| `testing` | Missing behavioral coverage and tests that give false confidence. |
| `requirements` | Gap between the resolved initiative description and the change. Select only after the requirements gate passes. |

The orchestrator may define a change-specific objective (name, goal, focus) when the change carries a concern the catalog does not name, and assigns it to the closest group.

## Groups

One reviewer covers the selected objectives of one group; a group with none selected spawns no reviewer.

| Group | Objectives |
|---|---|
| `behavior` | `correctness`, `reliability`, `requirements` |
| `security` | `security` |
| `quality` | `design`, `testing` |

## Ownership

One concern, one owner:

- Exploitable defect → `security`.
- Wrong runtime behavior, including a missing requirement → `behavior`.
- Structure or coverage concern without a defect → `quality`.
- Missing test for a defect → part of that defect, never a separate finding.

Concern owned by an objective selected in another group → one-line `NOTES` entry only: no validation, probe or comment draft. Owner not selected → report it as a full finding under the closest assigned objective.

## Repository rules

- **Contract vs behavior:** for changed HTTP endpoints and handlers, compare the documented contract (`ProducesResponseType`, OpenAPI, contract docs) with the actual status, headers and serialized body.
- **Host parity:** when the diff wires shared code into a new host or consumer, or the PR claims parity ("same as X"), list host-dependent inputs (serializer settings and converters, DI registrations, middleware order, config sources, auth schemes, routing) and compare against the reference host. Different wire output or config source for the same behavior is a defect.
- **`PR_CLAIMS`:** verify every supplied claim in assigned scope; a claim the code contradicts is a finding.
- **Exposure:** for anonymous or newly reachable endpoints, trace network exposure (published ports, ingress, security groups).
- **Reuse before reinventing:** when changed code adds functionality or a dependency, compare project utilities, framework APIs and referenced packages. Require semantic compatibility, not superficial similarity.
- **Test assertions:** tests for changed error, authorization or API contracts that assert only the status code leave body and schema unprotected; suggest asserting the raw body or a snapshot. Where the repository runs mutation testing (for example Stryker.NET), surviving mutants on changed lines are evidence of weak assertions. A missing test alone is not a bug.
- **Unconfirmed user-facing change** (`requirements`): alert/notification text or severity, a new alert, an API contract, or any user-facing attribute changed without the initiative description or its comments stating it. Ask for product-owner confirmation. Comments are confirmation evidence only, never requirements. Scope creep needs evidence beyond an unmapped symbol; supporting implementation is not scope creep.

## Finding content

- Report only concerns introduced or materially worsened by the change; existing code may establish the pattern, the finding anchors to the changed contribution. Exclude speculation, unrelated pre-existing issues, style and tooling-enforced concerns.
- Defects: trigger, incorrect behavior, impact, exact symbols; one defect per comment. Design and testing concerns: demonstrated cost and the smallest behavior-preserving correction, framed as a suggestion. Requirements: quote the required behavior from the supplied description when available, contrast it with the implemented behavior, never add the initiative ID or link.
