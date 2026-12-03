# Test Behavior, Not Implementation

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type callers branch on; assert exact wording only when the message is itself a public contract. Contract invariants, including compile-time checks, are behavior too.

Test at the lowest effective test level through the public interface of the module that owns the behavior. A seam is a place where behavior can change without editing the code at that location. Maximize test fidelity: keep internal collaborators real and place substitution seams at the outermost practical dependency boundaries.
