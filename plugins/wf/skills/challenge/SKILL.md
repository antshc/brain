---
name: challenge
description: >-
  Try to break a change, design or claim with one adversary per target in its own worktree; keep only what a rerun reproduces. Use for 'challenge this', 'find blind spots', 'stress test this', 'prove this', 'try it and see'. Not for PR review → `review`; showing a shape → `prototype`.
---

# Challenge

One adversary per target tries to break it in its own worktree. A finding survives only when a rerun reproduces it. Report findings; do not apply fixes. No findings means no counterexample within coverage, not proof of correctness. Example requests: [Examples](README.md).

## Frame

A target is what the caller names: a change (default: branch diff from merge base through the working tree), a design, or a claim. Split compound claims; give each an ID and confirm/refute criteria. *Use `sharpen` skill: restate each target's intent, using route `in your own words`.* Ask when intent is unclear. Record pinned revision, dirty inputs, optional caller method skills (skill, route, purpose), limits, optional baseline ref, `@outputPath`/`@outputBase` and retention. *Done when* every target has intent or criteria.

## Fan out

1. For each target, *Use `subagents` skill: select `reasoner` profile for `adversary` from a different model family than the producer.* Use the producer's model family when known; otherwise exclude the caller's known model family and report producer independence unverified. If neither is known, report the limitation; never claim cross-model independence.
2. *Use `git` skill: create one detached worktree per target, plus one per baseline ref, from the pinned revision with the scope's uncommitted changes, using route `Worktrees`.* Keep evidence folders outside the worktrees. No isolation → that target is blocked.
3. Spawn one `adversary-<id>` agent per target in one parallel response, general-purpose type, writes limited to its worktree and evidence folder. Targets sharing a mutable resource run one after another. Give each: target (intent or criteria), worktree, baseline worktree, evidence folder, known facts, suites, limits, caller method skills, this brief. *Done when* every adversary returned or is blocked.

> Break this target. Never spawn subagents; never load `research` or `challenge`. Load each caller method skill by name and route, in order. Run or extend an existing check; else write the smallest throwaway code calling the real code, in your worktree only. Prove each finding with a run against the real code: a failing test, repro script, or command output showing the wrong behavior. Claim: try to refute it; report the deciding run either way. Design: probe the current tree; state the limit. Leave out anything not run. No findings is valid. Return per finding or claim: title, `path:line` cause, exact command and working directory, actual output, required output, evidence paths; then coverage (scenarios and conditions exercised, also with no findings; unexercised scope) and blockers. Save repros and throwaway tests in the evidence folder.

## Verify

*Use `principles` skill: load `Prove it works` and apply it to each result.* Rerun each finding's command in its worktree. Keep it when the output shows the failure and breaks the intent, or decides the claim's criteria. Drop the rest with a reason. Merge findings sharing a root cause. A claim is `confirmed` or `refuted` only from a reproduced run; otherwise `inconclusive`, or `blocked` when nothing ran.

## Output

Save to `@outputPath` when given (a folder gets `<id>-<slug>.md` per target); otherwise return inline.

- **Intent** — restatement or claim criteria.
- **Findings** — per verified finding or claim verdict: command, output, how it breaks the intent or decides the claim, evidence paths.
- **Dropped** — count and reason.
- **Coverage** — checked, scenarios and conditions exercised (also with no findings), excluded, blockers.

Copy repros and patches to the evidence folder. Unless retention was requested, *Use `git` skill: remove each owned worktree, using route `Worktrees`.*
