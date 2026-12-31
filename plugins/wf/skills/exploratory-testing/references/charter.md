# Exercise charter

Investigate the charter question at its pinned revision; let observations guide exploration. No subagents or Challenge.

## Approach

- *Use `testing` skill: select test seam and run existing checks.* Prefer the smallest sufficient public API/service; keep internal collaborators real. GUI for UI-only risk, no API, API/visible-state divergence or required UI behavior; record why.
- When available, *Use `runtime` skill: operate the product through feature maps, using Mode: Exploratory.* Follow repository environment and resource guardrails. API writes ≠ GUI proof. Default local/mocked; apply Testing Autonomy and Cloud Safety to real/shared resources.
- Variations that challenge expectations: inputs, state, ordering, repetition, authorization, concurrency, boundaries and failures. Follow discoveries within stop rule and budget.
- Replayable evidence: existing checks/fixtures or smallest throwaway check in assigned worktree. No production edits or commits. Save evidence/checks outside worktree.

## Output

Return verdicts, replay commands and exact outputs, evidence, setup, feature/obligation IDs, dependency modes, exercised scenarios, excluded scope and blockers. Account for owned resources and cleanup; stop owned environments, preserve caller state.
