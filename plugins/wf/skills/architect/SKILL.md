---
name: architect
description: "Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape."
---

# Architect

Sketch types, function signatures, class shapes, and module boundaries with `not implemented` bodies and pseudocode. Synthesize across multiple perspectives, fill the gaps, then fill in code against the chosen sketch.

## Start

Open a todolist with one entry per phase before starting.

1. Ground
2. Sketch
3. Agree
4. Implement
5. Scrap

Artifacts live in `<repo-root>/tmp/design-<slug>/` (kebab-case slug; never system `/tmp`): `synthesis/` with `sketch/`, `module-map.md`, `rationale.md`. Pass absolute paths across every agent and skill boundary.

## Phase A: Ground the problem

Build a real mental model of every system the new code touches. Naming a file isn't grounding. Skip Phase A only when the work is genuinely greenfield with no surrounding system to integrate.

1. **Sharpen.** Read the repository glossary. *Use `sharpen` skill, route `sharpen`, on the user request,* in the glossary's ubiquitous language. The sharpened task is the task from here on.
2. **Scrap the docs.** Spawn one read-only `explore` subagent named `librarian` (spawn unavailable → do it here) with the task, touched paths and repository root. It scraps the repo docs for architecture, deployables, services, ADRs and Concepts that touch the task, and returns prose with links to the docs. Follow docs over drifting code.

The sharpened task, the librarian's prose and the doc links go straight into Phase B.

## Phase B: Sketch

Spawn exactly one `general-purpose` agent named `brainstorm`, read-only except for `synthesis/`. *Use `subagents` skill: select the `brainstorm` role's model and effort.* Pass [Brainstorm prompt](brainstorm.md) as its prompt, filled with the sharpened task, the librarian's prose and doc links, the repository root and the assigned `synthesis/` path. Brainstorm loads `coding` and `principles` itself. Spawn unavailable → stop and report the blocker; never sketch inline.

Design it twice. Require at least two structurally distinct whole-shape alternatives inside the call before it settles on one, even when the first looks sufficient. This is the **Exhaust the design space** principle made concrete. Whole-shape alternatives, not point fixes inside one shape.

Compare on interface depth. Prefer the design that hides more complexity behind a smaller, simpler public surface. A rich interface can keep call chains short by concentrating capability instead of scattering it across layers.

Read the returned package end to end. It must hold the caller's usage first, the type sketch derived from it (one file with new types and signatures for small changes; module map plus type definitions for larger work), and `rationale.md` shaped per [rationale-template.md](rationale-template.md), including usage, Docs basis and Synthesis decision. A missing part, or a module without documented placement → spawn a fresh `brainstorm` with the original inputs, the package and the named defects, at most twice; remaining gaps become open questions.

## Phase C: Agree (opt-in)

Default: proceed directly to implementation with the sketch. No human checkpoint.

The sketch can ship as its own commit either way, as the "scaffold first" mode of the **Foundational thinking** principle. Planned and scoped breakage during fill-in is fine, per **Outcome-oriented execution**. For adversarial pressure on the design before implementing, run the **challenge** skill on the sketch, on the opposite model family to `brainstorm`. Fill the gaps and fix the risks it finds; rerun it only to clarify what is still unproven, at most 3 runs. *Use `principles` skill: `Design it twice`, `Exhaust the design space`, `Screen design red flags`* as the adversary's method. Residual risks stay open questions. Write the result into `rationale.md` under `Open questions and risks` as `Challenge`.

If the human pushes back on the shape (in a checkpoint or after the fact), treat that as Phase A evidence. Re-ground and re-run Phase B before writing more code.

## Phase D: Implement against the sketch

Implement in this session, current working tree and branch; never delegate to `swarm`, implementation workers or `codey` agent. *Use `coding` skill: the architectural practices the sketch applied and the style rows for the touched languages.* *Use `principles` skill: `Foundational thinking`, `Outcome-oriented execution`, `Test behavior, not implementation`, `Fix root causes`.* Replace `not implemented` bodies with code, pseudocode with logic. The sketch is the contract. Deviations from it are signal to surface, not friction to absorb silently. If a function needs a parameter the sketch didn't anticipate, ask whether the sketch was wrong, the requirement was missed, or the implementation is overreaching; update the sketch. Done when no placeholder remains and build and tests pass.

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

1. Trace what's been built; rerun the `librarian` with the friction evidence.
2. Redesign as if the new constraints had been day-one assumptions, per **Redesign from first principles**.
3. Subtract before adding, per **Subtract before you add**. The new sketch should be smaller than the old one before it grows.
4. Return to Phase B with a fresh `brainstorm`.

## Outputs

The caller's usage is written first and the type sketch derived from it. One file with new types and signatures for small changes. Module map plus type definitions for larger work. The rationale ships alongside, shaped per [rationale-template.md](rationale-template.md), including the usage sketch, the synthesis decision and the Challenge result. Return the absolute artifact paths, the Challenge verdict, and the verified spec ref when handed off; implementation returns changed paths and verification.
