# Throwaway code

Strategy playbook: no existing test decides the claim as-is. Frame Strategy names a base test (closest test, fixtures, harness) or none.

## Workflow

1. **Locate.** Read only the narrow facts in `@proofRoot` needed to reach the real mechanism. *Done when* the call path is cited or a named gap blocks.
2. **Write.** Base test named → copy or extend it into a new `proof`-named case beside it, reusing its fixtures, setup and cleanup. None → write the smallest runnable artifact in the repository's language: a focused test in the existing test project, a console app or script calling the actual implementation, a CLI or real-SDK call against authorized resources, or a browser scenario with the existing test tooling. Call the existing code, never a copy. Assert the observable result from the criteria and print the deciding inputs and state. One command runs every case. Before nontrivial code → *Load and follow the `principles` skill to load `Prove it works` and apply it to the proof code and its deciding check.* *Done when* it builds.
3. **Run.** Base test → *Load and follow the `testing` skill to execute the new case and report actual assertions, using route `Run selected`.* Otherwise run the one command. `@baselineRoot` given → run the same code there. *Done when* deciding output is captured or execution is blocked.
4. **Rerun.** Rerun the exact deciding command once. *Done when* output matches or the mismatch is recorded.

## Constraints

- Ugly and local: no abstractions, polish, fixes or unrelated tests.
- Never weaken or edit the base test's existing assertions; add a case.
- Leave proof code in place for the orchestrator's rerun; it owns cleanup.
