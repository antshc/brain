# Behavioral verification

## Test behavior, not implementation

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Cover business rules at their owning boundary; cover interactions and workflows where they are composed. Prefer real collaborators when their interaction matters; substitute independent capabilities to focus the test.

Use component tests for representative workflows, meaningful interactions, critical failures and production composition. Use integration tests for real resource and protocol contracts. Reuse existing tests; add scenarios for distinct failure mechanisms and material risks.

Judge each test against four criteria:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.
- **Equivalence partitioning.** Test representative inputs from each behavioral equivalence class. Avoid redundant combinations.
- **Test pyramid.** Test at the lowest effective test level supported by the project.

Keep a test that catches broken behavior and survives internal changes. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type callers branch on; assert exact wording only when the message is itself a public contract. Assert effect multiplicity when contractual. Contract invariants, including compile-time checks, are behavior too.

## Prove it works

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can. A deterministic script that reruns the comparison beats a one-time look. Keep its output where the human can see it, and commit it only when the trail must be auditable later.

## Explain the number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run, mapped to source. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, vet perf measurement, limiter, repeatability, and relevance. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.
