# Verify

Answer a bounded risk, feasibility or mitigation question with runnable evidence, not design alternatives or production fixes.

- Frame the claim, trigger, failure, impact, target revision/environment, expected observation and coverage. Select the cheapest safe command, existing test or minimal probe that exercises the actual mechanism.
- Use an owned worktree and isolated test resources. Execute and capture the deciding observation; independently rerun against the pinned target. Verify a proposed mitigation separately against the original failure case. Reuse matching evidence; record why.
- Retain exact command, logs, report and any probe patch under the caller's destination; restore production-source edits. If access, prerequisites, execution or reproduction is blocked, state the exact blocker and next action.

## Output

Return the report path, observed outcome (reproduced | mitigation verified within stated conditions | not reproduced within tested coverage | inconclusive), method, expected/observed result, independent rerun, target identities and residual limits. Passing checks establish only tested coverage. No candidate selection or risk acceptance.
