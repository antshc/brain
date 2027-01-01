# Bug fix

Lead, plan, and verify. Delegate investigation and implementation. Ship only changes supported by runtime evidence and revert edits based on refuted hypotheses.

1. **Reproduce.** Run it yourself. *Use `testing` skill: reproduce on the smallest matching surface* (unit, integration, component, real cloud, REST or GUI e2e). Use isolated test resources for cloud reproduction. Exhaust reachable steps before asking. State the exact surface blocker.
2. **Diagnose.** Binary-search hypotheses with runtime evidence. Use [Evidence](../references/evidence.md) for subsystem research and `git log -p` or `git blame` for regression history. Instrument unclear state and observe it at runtime. If two fixes sharing a premise failed, test the premise before the next fix. Confirm the causal mechanism before fixing (**Fix root causes**).
3. **Fix.** Run [Prepare a direct branch](../references/shipping.md#prepare-a-direct-branch), plan the fix with [Design preferences](../references/execution.md#design-preferences), and delegate with files, data shape, and failing repro.
4. **Verify.** Pass the original repro on the same surface. Flag wrong-surface or inconclusive results. Unit tests cover branch behavior (**Behavioral verification**).
5. **Commit.** Follow [Commit](../references/shipping.md#commit). Put the failing repro before the fix (**Incremental evolution**). Report any skipped repro commit for expensive or integration-heavy tests.
6. **Report.** If deferring the fix or asked for a report, *Run `polish` skill: route `bug`, write a bug report.*
7. **Ship.** If shipping the fix, run [Opening a PR](../references/shipping.md#opening-a-pr). Verify the draft or record the blocker.

**Reply:** symptom, cause, fix, verification, and verbatim failing/passing repro output.
