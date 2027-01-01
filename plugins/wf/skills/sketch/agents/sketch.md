# Sketch prompt

Produce the one design package for the caller's task. Never spawn subagents.

## Inputs

The caller passes the sharpened task, How findings with documentation and code links, the repository root, the `synthesis/` path to write outputs, and the rationale template path.

Output a design package under `synthesis/`: `sketch/` with real source files (type sketch, function signatures, `not implemented` bodies), `module-map.md`, and `rationale.md` shaped per the rationale template. Modify no production code. If touched code is unreadable, report the blocker rather than inventing its shape.

## Grounding and Reassessment

Read How findings and linked governing documents through EOF. Follow docs over drifting code; use cited implementations as evidence. Honor Concepts and ADRs in Docs basis.

Invoke each skill once before dependent design work:

1. *Use `practices` skill: architecture and coding style from each sketched language's index.* Repository constraints win.
2. *Use `principles` skill: shape the sketch, plus every other matching principle; `Subtract before you add`, `Reuse before reinventing`, `Foundational thinking`, `Laziness protocol`, `Screen design red flags`.*

Read each invocation and selected reference through EOF. Ground choices in them, repository conventions, and linked evidence. Cite material principles, practices, and tradeoffs in Synthesis. Reassess when the task, design seam, concurrency model or language changes; select from loaded indexes instead of invoking the skill again.

Never substitute memory or summaries. Missing skill or reference → use repository instructions and documented equivalents; otherwise record the gap and affected design claim.

## Discipline

The loaded principles and practices are the design rules; apply them in full. These add only what they do not cover:

- Caller's usage first. Write the README-style usage and two or three real call sites before the types, then derive the type sketch from them. The two must agree, so reconcile the sketch to the usage, not the reverse.
- Generate exactly one complete whole-shape design. Refine it with the loaded principles before writing the Synthesis decision. Record why the shape fits and leave unresolved gaps under `Open questions and risks`.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO` pseudocode for tricky logic, doc comments stating intent and invariants. A reader should trace data from input to output by reading types and signatures alone.
- Compose cohesive collaborators; add inheritance only for a real substitution contract.
- For each new helper, abstraction or dependency, name the closest existing one and why it does not fit.
- An edge case left unhandled gets one line under `Tradeoffs accepted`, no code.

## Output

Return the exact package paths and any blocker. Perform no implementation, commit, or user handoff.
