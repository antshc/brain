---
name: copilot
description: >-
  Sketch types, signatures, and module structure before code, then stay in the
  loop while implementation fills in. Use for /copilot, 'sketch this',
  'design this', or non-trivial work where jumping to code would lock in the
  wrong shape.
---

# Copilot

Sketch types, function signatures, class shapes, and module boundaries with
`not implemented` bodies and pseudocode. Synthesize the evidence into one
complete shape, then fill in code against that shape.

## Start

Open a todolist with one entry per phase before starting.

1. Ground
2. Sketch
3. Agree
4. Implement
5. Scrap

Artifacts live in `<repo-root>/tmp/design-<slug>/` (kebab-case slug; never system
`/tmp`): `synthesis/` with `sketch/`, `module-map.md`, and `rationale.md`. Pass
absolute paths across every boundary.

## Phase A: Ground the problem

Build a real mental model of every system the new code touches. Naming a file
isn't grounding. Skip Phase A only when the work is genuinely greenfield with no
surrounding system to integrate.

1. **Sharpen.** Read the repository glossary. Apply the local
   [Sharpen instructions](sharpen.md): sharpen the user request in the
   glossary's ubiquitous language. The sharpened task is the task from here on.
2. **Ground.** Inspect the repository and governing docs directly.
   Use the sharpened task, repository/docs root, touched paths, and known
   checkout/ref to find documentation, code patterns, constraints,
   dependencies, and unknowns. Record cited findings inline. Reruns include new
   evidence. Blocked lookup → record the gap; do not invent findings.

The sharpened task and grounding findings go straight into Phase B.

## Phase B: Sketch

*Use `principles` skill: load and apply all applicable engineering principles, architecture profiles and language conventions; shape data, types, module ownership, interfaces, contracts, reuse and concurrent state.* Reassess when scope or phase changes.

Follow the [Sketch prompt](sketch-prompt.md) with the sharpened task, grounding
findings and evidence links (including
constraints, reusable code, and attention points), the repository root, the
assigned `synthesis/` path, and the [rationale template](rationale-template.md)
path. Read production code without modifying it; write only to `synthesis/`.

Generate exactly one complete whole-shape design for the package.

Read the returned package end to end. It must hold the caller's usage first, the
type sketch derived from it (one file with new types and signatures for small
changes; module map plus type definitions for larger work), and `rationale.md`
shaped per [rationale template](rationale-template.md), including usage, Docs
basis, and Synthesis decision. A missing part, or a module without documented
placement → revise the package directly with the original inputs and the named
defects, at most twice; remaining gaps become open questions.

**Done when:** every required package part exists and every gap is fixed or
recorded in `rationale.md`. Complete this before Phase C.

## Phase C: Agree

Run [Resolve open questions](resolve-open-questions.md).

The human checkpoint is the default. Stop after the resolved or recommended
open questions and risks are folded into the sketch. Print the absolute sketch
paths, open questions, and risks; then wait for the human before Phase D. Skip
the checkpoint only when the caller explicitly requests autonomous mode. In
autonomous mode, take each recommended option and record why.

The sketch may ship as a verifiable scaffold commit; planned, scoped breakage during fill-in is acceptable.

If the human pushes back on the shape, treat that as Phase A evidence. Re-ground
and re-run Phase B before writing more code.

**Done when:** [Resolve open questions](resolve-open-questions.md) finished on
the sketch and the default checkpoint completed, or the caller explicitly
selected autonomous mode. Never start Phase D, hand off, freeze a task graph,
or return without this.

## Phase D: Implement against the sketch

Implement in the target checkout's current branch. **MUST NOT** create or switch
branches or worktrees unless the user asks.

*Use `principles` skill: apply matching engineering principles and component conventions for implementation, refactoring, regression diagnosis and behavioral verification.*

Replace `not implemented` bodies with code, and pseudocode with logic. The sketch is the
contract. Deviations from it are signal to surface, not friction to absorb
silently. If a function needs a parameter the sketch didn't anticipate, ask
whether the sketch was wrong, the requirement was missed, or the implementation
is overreaching; update the sketch. Done when no placeholder remains and build
and tests pass.

## Phase E: Scrap when the architecture is wrong

If implementation keeps producing friction the sketch can't absorb, throw the
sketch out. Don't bolt fixes onto a wrong design.

*Use `principles` skill: reassess failed assumptions, domain ownership and architectural complexity before redesigning.*

The signal is a *pattern*, not a single instance. Tells:

- The same shape of workaround appearing repeatedly across unrelated code.
- Multiple unrelated edge cases that all need special-case branches.
- Types that need escape hatches (`any`, casts, optional fields always set in
  practice) to compile.
- The "we need a lock" reflex when the sketch said the state wasn't shared.
- Callers having to know the abstraction's internal rules to use it.
- Two or more independent Phase D deviations of the same shape across the
  implementation.

Use judgment. A few edge cases don't condemn an architecture. Some problems are
legitimately complex. Complexity in the data is not complexity in the design.

When you scrap:

1. Trace what's been built; repeat the Phase A grounding with the friction
   evidence.
2. Redesign as if the new constraints had been foundational. Make the revised sketch smaller before it grows.
3. Return to Phase B and create a revised sketch.

## Outputs

The caller's usage is written first and the type sketch derived from it. One
file with new types and signatures for small changes. Module map plus type
definitions for larger work. The rationale ships alongside, shaped per
[rationale-template.md](rationale-template.md), including the usage sketch, the
synthesis decision, and any open questions. Return the absolute artifact paths
and the verified spec ref when handed off; implementation returns changed paths
and verification.
