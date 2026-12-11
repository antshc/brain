# Bug review

Follow the shared contract; return `AXIS: bugs`. Review every assigned file and affected behavior; continue after the first finding.

## Inspection

- Correctness: input/state validity, null/empty/boundary cases, invariants, state transitions, cross-symbol contracts and affected callers.
- Reliability: exception propagation, fallbacks, retries/idempotency, cancellation, async tasks, races/synchronization, resource ownership/disposal, transaction boundaries, timeouts and bounded work.
- Compatibility: public interfaces, serialized/persisted formats, defaults, migrations, mixed versions, DI/config activation and deployment behavior.
- Security: authentication/authorization, input validation, secrets, trust boundaries and data exposure.
- Performance: demonstrated material hot-path, I/O/query, allocation or work-amplification regressions.

## Evidence gate

Discover plausible defects introduced by this diff. Validate the triggering input/state/environment/path, code evidence, incorrect behavior and impact. Classify as verified when established, suspected when concrete evidence supports a risk but confirmation is incomplete, or unverified/dismissed per the shared contract. Compare base behavior, inspect relevant guards, callers, contracts and tests. Trace beyond changed lines as needed; missing tests alone do not prove a defect.

Exclude speculation, unrelated pre-existing bugs, intentional changes without demonstrated defects, style and duplicate root causes. Keep unsupported candidates out of PR comments; retain their classification. When missing context prevents required coverage, return partial results and the shared failure status with unchecked scope. Do not claim checks ran unless executed. Use only authorized, safe checks; do not modify source or external state.

## Finding content

Include the trigger, incorrect behavior, and impact in the shared conversation draft. Cite exact symbols/code evidence; anchor the smallest relevant changed right-side line. One actionable defect per comment.

Return every candidate with its classification, ordered by impact; no finding limit. Report empty findings only after complete assigned coverage. Quality/design suggestions belong to other axes.
