# Evidence routing

Resolve technical questions during Ground and before each Review round, including greenfield. Use existing procedures; do not duplicate their internals. Gather evidence separately from design acceptance.

## Route

Take the first applicable route per question; reevaluate after each result.

| Condition | Action |
|---|---|
| Reliable evidence answers it for the same sketch revision and environment/version | Reuse; record the answer |
| Needs facts from codebase, installed NuGet packages, cloud/API or web docs | Research |
| Needs observed behavior or a material falsifiable design claim with a safe runnable target | Challenge |
| Needs user intent, policy, tradeoff or unavailable authority | Recommend and document a reversible choice; ask only when authority is required or checkpoint was requested |

After questions, screen falsifiable correctness, security, reliability, compatibility and expensive-to-reverse claims. Automatically challenge each uncovered material claim with a safe runnable target. No safe target → record limitation; ask only for necessary permission or business choice.

After a routed user answer, run Repo docs Delta scan.

## Research

*Use `research` skill: investigate the question across source, docs, packages, cloud limits or web evidence.* Pass one sharp question, decision/current sketch, repo constraints, version, and architectural implication; save to absolute `<artifact-root>/research/<question-slug>.md`. Research owns discovery and fan-out. Do not dispatch separate research agents.

Read final artifacts and check cited versions. Add findings before the runner or review; route empirical unknowns to Challenge.

## Challenge

*Use `challenge` skill: test a scoped change or design claim for reproducible counterexamples.* Pass intent, scope, pinned revision, runnable target, prior reproductions, known suites, launch/harness root, explicit checkout, safety limits, exact `@outputPath=<artifact-root>/challenge-this.md` and `@outputBase=<repo-root>`. For per-claim runs, use distinct worker destinations and aggregate in `review-log.md`.

Architect interprets findings. Resolve verified contract findings through *Run `prototype` skill: route `code`, derive runnable interface corrections.* No findings is valid; blocked coverage remains explicit.

## Outcomes and reuse

Record question/claim, sketch revision, environment/version, paths, outcome and Challenge coverage.

| Outcome | Action |
|---|---|
| Confirmed and compatible | Close; cite in rationale |
| Refuted or verified finding | Without checkpoint, apply supported correction and log rationale; with checkpoint, present proposed correction |
| Verified contract finding | Run Prototype `code`, then act as verified finding |
| Inconclusive | Preserve unknown, missing evidence and impact |
| Tool/permission/sandbox unavailable | Record blocker; invent no result |
| Material change | Recheck only invalidated assumptions |
| Unchanged question/dependencies/sketch | Reuse matching prior evidence and Challenge coverage |

Retry once per question/revision only when new evidence or setup addresses failure. Without checkpoint, apply evidence-backed corrections before completion; with checkpoint, require approval. Neither path permits production code during Review.

Return control to Phase B after Ground or Phase C before continuing.
