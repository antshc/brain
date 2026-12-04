# Existing test

Strategy playbook: the Frame names an existing test whose assertions decide the claim as-is.

## Workflow

1. **Run.** *Load and follow the `testing` skill to execute the Frame Strategy's selected test in `@proofRoot` within Limits and report actual assertions, using route `Run selected`.* Keep its narrow filter and cloud gates. *Done when* executed test names, counts and deciding assertion output are captured, or execution is blocked.
2. **Baseline.** `@baselineRoot` given → run the same selection there. *Done when* both outputs are captured or attribution is marked unproven.
3. **Rerun.** Rerun the exact deciding command once. *Done when* output matches or the mismatch is recorded.

The test runs but its assertions do not decide the criteria → stop and return `Strategy mismatch: throwaway code needed` with the output; never edit the test into a different claim here.
