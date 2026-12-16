# Evidence routing

Resolve technical questions during Architect Ground and before each Review round, including greenfield. Use existing procedures; **MUST NOT** duplicate their internals, even if simpler. Gather evidence separately from design acceptance.

## Route

Take the first applicable route per question; reevaluate after each result.

| Condition | Action |
|---|---|
| Reliable evidence answers it for the same sketch revision and environment/version | Reuse; record the answer |
| Needs facts from the codebase, installed NuGet packages, cloud/API, or web documentation | Research |
| Needs observed behavior, or a material falsifiable design claim, with a safe runnable target | Challenge this |
| Needs user intent, policy, tradeoff, or unavailable authority, including a docs conflict in `review-log.md` the evidence cannot settle | Recommend and document a reversible choice; ask only when authority is required or a checkpoint was requested |

After resolving questions, screen the synthesized sketch for falsifiable claims affecting correctness, security, reliability, compatibility, or expensive-to-reverse boundaries. Automatically challenge each uncovered material claim with a safe runnable target. Derive intent, scope, claim, and target from sketch/user brief. No safe target → record limitation; ask only for necessary permission or business choice.

After any user answer to a routed question, run the Repo docs scan's Delta scan so newly relevant Concepts, ADRs and services load once and join `docs-index.md`.

## Research

*Load and follow the `research` skill to investigate technical questions across source code, docs, packages, cloud limits, and the web via discovered specialists or subagents.* Research spawns its own route agents (`codebase` for codebase and NuGet evidence) and owns routing and synthesis for this call. Pass:

- `@question`: one sharp question, decision/current sketch, repo constraints, version, and architecture-changing fact needed. Package claim → name the type or member and the claim to confirm.
- Save path: absolute `<artifact-root>/research/<question-slug>.md`; distinct slugs for separate questions, one path per independent question.
- Framing: answer, architectural implications, primary-source citations, version/applicability constraints, unknowns/blockers, and artifact path.

Put framing and destinations in the request; Research owns discovery, classification, and fan-out and returns report pointers. **MUST NOT** dispatch separate research agents. Index the caller-selected report paths in the artifact root; no specialist may override them.

Read final artifacts; check cited conclusions and applicable versions. Add findings to grounding/rationale before the Architect runner or review; route empirical unknowns to Challenge this.

## Challenge this

*Load and follow the `challenge-this` skill to adversarially test a change or design for reproducible counterexamples*. Pass intent, scope/material claim, pinned revision, runnable target, prior reproductions, known suites, original launch/harness root, explicit checkout, safety limits, exact `@outputPath=<artifact-root>/challenge-this.md` and repository root as `@outputBase`. For per-claim runs, select distinct report/worker destinations before dispatch and aggregate coverage in the review log. Challenge this owns its adversary and independent reruns; no duplicated procedure or internal resource access.

Design interprets returned findings. Resolve verified contract findings through the `prototype` skill's `code` route. No verified findings is valid; blocked coverage remains explicit.

## Outcomes and reuse

Record question/claim, sketch revision, environment/version, evidence paths, outcome, and Challenge this coverage in the artifact root's `review-log.md`, including artifacts saved elsewhere.

| Outcome | Action |
|---|---|
| Confirmed and compatible | Close factual question; cite evidence in rationale |
| Refuted or verified finding | Without checkpoint: apply supported correction and log rationale; with checkpoint: present proposed correction for acceptance |
| Verified Challenge this finding on a contract (interface, invariant, ordering, error mode, configuration, seam, adapter) | *Load and follow the `prototype` skill to derive the correction as runnable interface options with a recommendation, using route `code`*, then act as for a verified finding |
| Inconclusive | Preserve unknown, missing evidence, and impact |
| Tool, permission, or sandbox unavailable | Record blocker; invent no result |
| Material change | Recheck only invalidated assumptions |
| Unchanged question, dependencies, and sketch | Reuse matching prior execution evidence and Challenge this coverage |

Retry once per question/revision only when new evidence or setup addresses the failure; otherwise record blocker/unknown. Without checkpoint, apply evidence-backed Challenge this corrections to the sketch; with checkpoint, require approval for proposed corrections. Neither path permits production code before Phase E.

Return control to the orchestrator for **Phase B: Sketch** after Ground, or **Phase C: Review** before continuing.
