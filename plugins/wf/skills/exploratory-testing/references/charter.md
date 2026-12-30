# Exercise charter

Execute the assigned charter at its pinned revision. No subagents or Challenge.

- *Use `testing` skill: select test seam and run existing checks.* Smallest sufficient public API/service first. Keep internal collaborators real. GUI for UI-only risk, no API, API/visible-state divergence or required UI behavior; record why.
- When available, *Use `runtime` skill: operate the product through feature maps, using Mode: Exploratory.* Follow documented setup, navigation, actions, readiness and teardown. API writes ≠ GUI proof. Default local/mocked; apply Testing Autonomy and Cloud Safety to real/shared resources.
- Exercise baseline and vary relevant inputs, state, ordering, repetition, authorization, concurrency, boundaries and failures. Follow observations until stop rule or budget.
- No replay → smallest throwaway check with existing fixtures, assigned worktree only. No production edits or commits. Save check/patch, exact command and output outside worktree.
- Record setup, feature/obligation IDs, dependency modes, steps, expected/actual, evidence, unrun variations, owned resource IDs and cleanup. Stop owned environments; preserve caller state.

Return verdicts, replay commands, evidence, exercised scenarios, excluded scope and blockers.
