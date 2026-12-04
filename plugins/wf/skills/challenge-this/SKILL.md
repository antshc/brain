---
name: challenge-this
description: >-
  Adversarially test a change or design and report reproducible counterexamples. Use for 'challenge this', 'break this design', 'find blind spots', or 'stress test this change'. Not for ordinary PR review → `review`.
---

# Challenge this

Adversaries try to break a change or design in their own worktrees. A finding survives only when its run reproduces. Report findings; do not apply fixes. No verified findings means no counterexample found within the reported coverage, not proof of correctness.

For example requests, read [Examples](README.md) in full.

## Inputs

- Scope/diff/PR/design and intent; default scope is branch merge-base through working tree, including scoped dirty inputs.
- Pinned target/baseline, safe runnable target, repository facts, prior evidence and runtime/safety limits.
- `adversaries=1|2|3`, default `1`; independent of design candidate counts.
- `@outputPath`, `@outputBase` for a saved report and its evidence folder; no save requested → inline. Missing requested destination → return findings inline and report the blocker.
- Retention when a follow-up needs runnable state.

## Frame

Read relevant repository architecture, ADRs/Concepts and glossary. Derive intent from the user, commits and PR description. *Load and follow the `sharpen` skill to restate the change's intent, using route `in your own words`.* Ask when intent is unclear. Pin committed refs and record dirty inputs; for CLI-only evidence scope the claim, command and observation instead of requiring a diff. Done when intent, scope/revision, safe target and limits are explicit.

Reject an adversary count outside the documented values before dispatch. Resolve relative report paths only against the supplied absolute base; an absent/ambiguous base blocks saving, not independent investigation.

## Fan out

1. **Seats.** *Load and follow the `subagents` skill to select the model and effort for an ordered model panel* with the `challenge-this reviewers` role and the resolved adversary count. No seat available → report blocked coverage and stop. *Done when* every seat has a model or a reported drop.
2. **Worktrees.** *Load and follow the `git` skill to create one detached worktree per seat from the pinned target, using route `Worktrees`;* copy the scope's uncommitted changes into each. Keep ownership records and evidence folders (`<@outputBase>/adversary-<n>/` when saving) outside the worktrees. Isolation unavailable → that seat is blocked. *Done when* every seat has its own worktree or a blocker.
3. **Spawn.** Read [Adversary prompt](references/adversary-prompt.md) in full; fill every placeholder per seat. Spawn one skill-capable `general-purpose` adversary per seat, together in the background, with its completed prompt, resolved model and effort, `name` `adversary-<n>`; writes limited to its worktree and evidence folder. No output from a seat → continue with the rest and note the dropout. *Done when* every adversary returned findings or a named blocker.

## Verify

*Load and follow the `principles` skill to load `Prove it works` and apply it to each finding.* Rerun each finding's exact command in its adversary's worktree against the pinned target. Keep a finding when the rerun output shows the failure and the failure breaks intent. Source-only conclusions, an unrelated failure, missing assertion, zero tests, unreproducible output or modified behavior outside scope cannot establish the defect; drop with reasons. Merge findings sharing a root cause; keep distinct affected behaviors and adversary provenance. Reuse prior reproductions only for unchanged scope/revision/dependencies/environment.

Adversaries find different failures: keep every verified finding, never pick one adversary's list, judge between adversaries, or graft. Done when every finding is verified, dropped or explicitly blocked.

## Output

- **Intent** — restatement and expected behavior.
- **Scope** — target/baseline, dirty inputs, environment, tested/excluded areas and blockers, including dropped seats and models used.
- **Findings** — each verified failure: title, root cause/location, exact command/working directory, expected/actual output, violated intent, evidence/patch paths and adversaries. Say `no verified findings` when empty; report incomplete coverage separately.
- **Dropped** — per adversary, the count of dropped findings and why.
- **Handoff** — retained evidence, resource/worktree ownership and cleanup outcome. Contract findings return to their caller; Wayfinder retains its Contract design Choice/selected-only integration gate; Challenge this supplies no interface redesign or fixes.

Copy repro scripts and patches to the evidence folder, then *Load and follow the `git` skill to remove each owned worktree, using route `Worktrees`,* unless Retention was requested; hand retained worktrees back with ownership records. Done when every resource is removed or explicitly handed back.

## Completion criteria

- Every seat/finding is accounted for; an unavailable worker/runtime is incomplete coverage, not a clean review.
- Every retained finding has a rerun reproducing a failure that violates intent; every dropped finding has a reason.
- Requested reports and reusable patches survive cleanup at the caller-selected destinations, or missing artifacts are reported.
