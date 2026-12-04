---
name: challenge-this
description: >-
  Try to break a change, design or claim with one adversary per target in its own worktree; keep only what a rerun reproduces. Use for 'challenge this', 'find blind spots', 'stress test this', 'prove this', 'try it and see'. Not for PR review → `review`; showing a shape → `prototype`.
---

# Challenge this

One adversary per target tries to break it in its own worktree. A finding survives only when a rerun reproduces it. Report findings; do not apply fixes. No findings means no counterexample within coverage, not proof of correctness. Example requests: [Examples](README.md).

## Frame

A target is what the caller names: a change (default: branch diff from merge base through the working tree), a design, or a claim. Split compound claims; give each an ID and confirm/refute criteria. *Load and follow the `sharpen` skill to restate each target's intent, using route `in your own words`.* Ask when intent is unclear. Record pinned revision, dirty inputs, limits, optional baseline ref, `@outputPath`/`@outputBase` and retention. *Done when* every target has intent or criteria.

## Fan out

1. *Load and follow the `subagents` skill to resolve the model and reasoning effort for role `adversary`, using route `Model selection`.*
2. *Load and follow the `git` skill to create one detached worktree per target, plus one per baseline ref, from the pinned revision with the scope's uncommitted changes, using route `Worktrees`.* Keep evidence folders outside the worktrees. No isolation → that target is blocked.
3. Read [Adversary prompt](adversary-prompt.md); fill it per target. Spawn one `general-purpose` adversary per target in one parallel response, `name` `adversary-<id>`, writes limited to its worktree and evidence folder. Targets sharing a mutable resource run one after another. *Done when* every adversary returned or is blocked.

## Verify

*Load and follow the `principles` skill to load `Prove it works` and apply it to each result.* Rerun each finding's command in its worktree. Keep it when the output shows the failure and breaks the intent, or decides the claim's criteria. Drop the rest with a reason. Merge findings sharing a root cause. A claim is `confirmed` or `refuted` only from a reproduced run; otherwise `inconclusive`, or `blocked` when nothing ran.

## Output

Save to `@outputPath` when given (a folder gets `<id>-<slug>.md` per target); otherwise return inline.

- **Intent** — restatement or claim criteria.
- **Findings** — per verified finding or claim verdict: command, output, how it breaks the intent or decides the claim, evidence paths.
- **Dropped** — count and reason.
- **Coverage** — checked, excluded, blockers.

Copy repros and patches to the evidence folder. Unless retention was requested, *Load and follow the `git` skill to remove each owned worktree, using route `Worktrees`.*
