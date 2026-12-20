# Bug

One defect from observed behavior. Inputs: affected users/behavior, expected outcome, impact, boundaries, setup, reproduction, evidence and context. Derive omitted facts only from evidence. Unknown required details → `Unknown`.

1. **Impact.** State affected behavior/users, actual vs expected, user/system effect, boundaries and definition of fixed. Business language: cloud resources, public contracts and visible UI names allowed. Omit internal components, class/method/variable names and paths.
2. **Evidence.** Inspect nearby docs, tests, configuration, logs and implementation when useful. Unclear path → *Use `subagents` skill: select `lookup` profile.* Spawn a built-in `explore` agent for a bounded, read-only lookup. Request facts with `path:line` evidence. Blocked → report gap, continue. Stop when report is grounded. No independent diagnosis.
3. **Reproduce.** Required setup only, then numbered actions to observed result. Keep exact steps, labels, errors and identifiers. Actions contain no expected outcomes.
4. **Compare.** Actual Results → observations. Expected Results and definition of fixed → one observable required behavior, normalized by Requirements. Keep evidence and technical context in notes, with explicit unknowns. Include root cause only if established.
5. **Update.** Preserve prior observations and evidence. Distinguish new evidence.

Return one Bug template body.
