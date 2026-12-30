# Exercise charter

Run one assigned charter at its pinned revision. Follow observations until the stop rule; do not spawn workers or run Challenge.

- *Use `testing` skill: select the smallest sufficient seam and run existing checks.* Prefer the public service/component API, then a running app API. Enter through the interface owning behavior; keep internal collaborators real. GUI for UI-only risks, unavailable APIs, API/visible-state divergence or explicit UI requirements; record why.
- When available, *Use `runtime` skill: operate the product with feature maps, using Mode: Exploratory.* Use map setup, navigation, semantic product steps and teardown; start through documented localInstance/runtime commands. Do not mistake API writes or arrange steps for GUI proof. Default to local or mocked environments; apply Testing Autonomy and Cloud Safety to real/shared resources and Runtime guardrails to product operations.
- Run relevant existing tests first; then exercise the expected behavior and vary inputs, state, ordering, repetition, authorization, boundaries, concurrency, failures or mixed versions as relevant. Adapt variations to observations without exceeding charter scope, authority or budget.
- No existing replay → write the smallest throwaway check at the chosen seam, reuse fixtures, edit only the assigned worktree. No production edits or commits. Save test copy/patch, exact command and output in the evidence folder.
- Per scenario record setup, feature/obligation IDs, dependency modes, steps, expected and actual, evidence path, resource IDs and cleanup. Stop owned environments and remove only run-owned resources under safety rules. Record any unrun variation and reason.

Return charter findings or verdicts, replay commands and evidence, exercised scenarios, excluded scope and blockers. A deviation supported only by an inferred expectation is an observation; claim confirmation/refutation requires a deciding run.
