---
name: sketch
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /sketch, 'sketch this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
---

# Sketch

Sketch types, function signatures, class shapes, and module boundaries with `not implemented` bodies and pseudocode. Synthesize across multiple perspectives, fill the gaps, then fill in code against the chosen sketch.

## Start

Open a todolist with one entry per phase before starting.

1. Ground
2. Sketch
3. Agree
4. Implement
5. Scrap

Artifacts live in `<repo-root>/tmp/design-<slug>/` (kebab-case slug; never system `/tmp`): `synthesis/` with `sketch/`, `module-map.md`, `rationale.md`. Pass absolute paths across every agent and skill boundary.

## Simple design (fast path)

Simple = all true: one module, one-file sketch, no new cross-module public surface, dependency, contract, persistence or security boundary, easily reversible. Any doubt → full flow.

1. A: sharpen and read touched docs yourself; no `librarian`.
2. B: one `brainy`; skip **Fill design gaps** (no opposite-family agent).
3. C: you (orchestrator) resolve open questions and risks directly: check evidence with grep/view, pick the best option, record it in `rationale.md`, fold into the sketch. No [Resolve open questions](resolve-open-questions.md) run, no subagents, no human checkpoint.
4. D/E: unchanged. Risk or complexity surfaces in B or C → upgrade to full flow.

## Phase A: Ground the problem

Build a real mental model of every system the new code touches. Naming a file isn't grounding. Skip Phase A only when the work is genuinely greenfield with no surrounding system to integrate.

1. **Sharpen.** Read the repository glossary. *Use `sharpen` skill, routes `in your own words` then `sharpen`, on the user request,* in the glossary's ubiquitous language. The sharpened task is the task from here on.
2. **Scrape the docs.** *Use `subagents` skill: select the `how` role's model, effort and context tier.* Spawn one read-only `explore` subagent with `librarian` as its `name` parameter and a task-specific title. Pass [Librarian prompt](agents/librarian.md) as its prompt, with the task, touched paths and repository root (reruns include new evidence). Spawn unavailable → follow the prompt inline.

The sharpened task and all librarian findings go straight into Phase B.

## Phase B: Sketch

Spawn exactly one `general-purpose` agent with `brainy` as its `name` parameter (not prompt text), read-only except for `synthesis/`. *Use `subagents` skill: select the `brainy` role's model and effort.* Pass [Sketch prompt](agents/sketch.md) as its prompt, filled with the sharpened task, the librarian's prose and doc links (including attention points), the repository root, the assigned `synthesis/` path and the [rationale template](rationale-template.md) path. Brainy loads `coding` and `principles` itself. Spawn unavailable → stop and report the blocker; never sketch inline.

Generate exactly one complete whole-shape design for the package.

Read the returned package end to end. It must hold the caller's usage first, the type sketch derived from it (one file with new types and signatures for small changes; module map plus type definitions for larger work), and `rationale.md` shaped per [rationale-template.md](rationale-template.md), including usage, Docs basis and Synthesis decision. A missing part, or a module without documented placement → spawn a fresh `brainy` with the original inputs, the package and the named defects, at most twice; remaining gaps become open questions.

**Fill design gaps.** Skip for simple designs. Otherwise spawn a fresh `general-purpose` agent with `brainy` as its `name` parameter, on the opposite model family to the first `brainy`. From `subagents`, select the `brainy` role entry from that family. Pass the package path, its inputs and this paragraph; it edits only `synthesis/` and spawns no subagents. Spawn unavailable → stop and report the blocker; never fill gaps inline. The agent runs: *Use `principles` skill: refine the single candidate; `Exhaust the design space`, `Screen design red flags`.* Before finalizing synthesis, trace the sketched call sites through the public types and module owners. Check that copying the nearest example preserves repo-wide invariants. Hide coordination and policy behind the smallest public surface callers need. Revise the same sketch and record unresolved decisions or missing evidence under `Open questions and risks`. Do not invoke Challenge or run code in Phase B.

**Done when:** the opposite-family `brainy` screened the single sketch (simple designs: skipped) and every gap is fixed or recorded in `rationale.md`. Complete this before Phase C, even with a checkpoint.

## Phase C: Agree

Simple designs: orchestrator resolves open questions and risks directly (see Simple design); skip the run below. Otherwise run [Resolve open questions](resolve-open-questions.md). Only the human checkpoint is opt-in. Default: proceed directly to implementation. No human checkpoint.

The sketch can ship as its own commit either way, as the "scaffold first" mode of the **Foundational thinking** principle. Planned and scoped breakage during fill-in is fine, per **Outcome-oriented execution**.

If the human pushes back on the shape (in a checkpoint or after the fact), treat that as Phase A evidence. Re-ground and re-run Phase B before writing more code.

*Done when* [Resolve open questions](resolve-open-questions.md) finished on the screened sketch (simple designs: orchestrator resolved every question and risk). Never start Phase D, hand off, freeze a task graph or return without it.

## Phase D: Implement against the sketch

*Load and follow `coding` skill practices: all architectural practices in the touched language's index, plus its matching style rules.* (because the architecture mandates them); **MUST** apply every one in full, never skip one. *Use `principles` skill: `Foundational thinking`, `Outcome-oriented execution`, `Test behavior, not implementation`, `Fix root causes`.* Replace `not implemented` bodies with code, pseudocode with logic. The sketch is the contract. Deviations from it are signal to surface, not friction to absorb silently. If a function needs a parameter the sketch didn't anticipate, ask whether the sketch was wrong, the requirement was missed, or the implementation is overreaching; update the sketch. Done when no placeholder remains and build and tests pass.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch can't absorb, throw the sketch out. Don't bolt fixes onto a wrong design, per **Redesign from first principles** and **Fix root causes**.

The signal is a *pattern*, not single instances. Tells:

- The same shape of workaround appearing repeatedly across unrelated code.
- Multiple unrelated edge cases that all need special-case branches.
- Types that need escape hatches (`any`, casts, optional fields always set in practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers having to know the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape across the implementation.

Use judgment. A few edge cases don't condemn an architecture. Some problems are legitimately complex. Complexity in the data is not complexity in the design.

When you scrap:

1. Trace what's been built; rerun the `librarian` as in Phase A with the friction evidence.
2. Redesign as if the new constraints had been day-one assumptions, per **Redesign from first principles**.
3. Subtract before adding, per **Subtract before you add**. The new sketch should be smaller than the old one before it grows.
4. Return to Phase B with a fresh `brainy`.

## Outputs

The caller's usage is written first and the type sketch derived from it. One file with new types and signatures for small changes. Module map plus type definitions for larger work. The rationale ships alongside, shaped per [rationale-template.md](rationale-template.md), including the usage sketch, the synthesis decision and any open questions. Return the absolute artifact paths and the verified spec ref when handed off; implementation returns changed paths and verification.
