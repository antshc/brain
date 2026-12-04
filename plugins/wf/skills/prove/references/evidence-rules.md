# Evidence rules

Every `prover` worker applies these and returns inline in the Return shape.

## Rules

- **MUST** reserve `confirmed` and `refuted` for deciding execution evidence. Source reading, docs, unexecuted code, a successful build, a clean exit, zero tests or a missing assertion cannot decide. No execution possible → `blocked`; insufficient output → `inconclusive`.
- Mocks or emulators that remove the suspect boundary cannot prove it.
- Never weaken assertions or skip failing tests to obtain proof.
- Change code only inside `@proofRoot`; do not commit or push.
- Keep state local or in authorized sandboxes; verify cloud identity first; never install CLIs, log in or expand credentials. Redact secrets.
- Label source-based context separately; never claim a run that did not happen.

## Return

- **ID** — claim ID from Frame.
- **Method** — strategy, selected or base test, and why.
- **Observation** — exact command, working directory, revision/patch, actual vs expected output, rerun output; tests add executed names and pass/fail/skip counts. No run → the blocker.
- **Conclusion** — `confirmed | refuted | inconclusive | blocked` for stated conditions; baseline attribution or why unproven; limits and next check.
- **Framing fields** — every extra field the requested framing names.
- **New claims** — newly discovered risks for the caller.
- **Evidence** — log/patch paths.
- **Resources** — created files, proof code, cloud resources and retention needs.
