# Behavioral verification

## Test behavior, not implementation

Test observable behavior through public interfaces: returned values, errors, readable state, external effects and contract invariants (including compile-time checks). Derive expected outcomes from requirements.

- **Test ownership.** Cover business rules at their owning boundary. Cover interactions and workflows where they are composed.
- **Test seams.** Choose the lowest effective test level. Prefer real collaborators when their interaction matters; substitute independent capabilities to focus the test.
- **Component tests.** Cover representative workflows, meaningful interactions, critical failures and production composition. Use integration tests for real resource and protocol contracts.
- **Minimal coverage.** Reuse existing tests, select representative equivalence classes and cover meaningful boundaries. Add scenarios for distinct failure mechanisms and material risks.
- **Test effectiveness.** Keep tests that fail when behavior breaks and survive behavior-preserving refactoring. Rewrite or delete ineffective and redundant tests.

Assert the error type callers branch on, message wording and effect multiplicity when contractual. Pair prohibited behavior with a scenario where it is permitted.

## Prove it works

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can. A deterministic script that reruns the comparison beats a one-time look. Keep its output where the human can see it, and commit it only when the trail must be auditable later.

## Explain the number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run, mapped to source. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, vet perf measurement, limiter, repeatability, and relevance. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.
