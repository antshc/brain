# Sketch prompt

Produce the one design package for the caller's task. Never delegate the work.

## Inputs

Use the sharpened task, grounding findings with documentation and code links,
the repository root, the `synthesis/` path to write outputs, and the rationale
template path.

Output a design package under `synthesis/`: `sketch/` with real source files
(type sketch, function signatures, `not implemented` bodies), `module-map.md`,
and `rationale.md` shaped per the rationale template. Modify no production
code. If touched code is unreadable, report the blocker rather than inventing
its shape.

## Grounding and Reassessment

Read grounding findings and linked governing documents through EOF. Follow docs
over drifting code; use cited implementations as evidence. Honor Concepts and
ADRs in Docs basis.

Ground choices in the loaded principles, repository conventions and linked evidence. Cite material principles and tradeoffs in Synthesis. Reassess when the task, design seam, concurrency model or language changes.

## Discipline

- Caller's usage first. Write README-style usage and two or three real call sites before deriving types. Reconcile the sketch to the usage.
- Generate exactly one complete whole-shape design. Record why it fits and leave unresolved gaps under `Open questions and risks`.
- Make boundaries visible with real type signatures, `not implemented` bodies, `// TODO` pseudocode for tricky logic and comments stating non-obvious intent and invariants. Place modules according to governing docs.

Produce the best single design you can make. Design so a change that looks right from one file is right for the whole repository.

## Output

Return the exact package paths and any blocker. Perform no implementation,
commit, or user handoff.
