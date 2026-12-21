# Sketch prompt

Produce the one design package for the caller's task. Never spawn subagents.

## Inputs

The caller passes the sharpened task, How findings with documentation and code links, the repository root, the `synthesis/` path to write outputs, and the rationale template path.

Output a design package under `synthesis/`: `sketch/` with real source files (type sketch, function signatures, `not implemented` bodies), `module-map.md`, and `rationale.md` shaped per the rationale template. Modify no production code. If touched code is unreadable, report the blocker rather than inventing its shape.

## Load first

1. Read How findings and the linked governing documents. Follow docs over drifting code; use cited existing implementations to ground the sketch. Honor Concepts and ADRs; cite them in Docs basis.
2. **Grounding and Reassessment:** Read each invoked skill and every selected reference through EOF. Select applicable repository instructions and index entries for principles, practices, concepts, architecture, code style, and testing. Reassess when the task, phase, or touched language changes.
3. *Use `practices` skill: load and apply matching repository styles and architectural practices.* Repo constraints win.
4. *Use `principles` skill: load and apply matching indexed principles for design.* Cite the principles that shape the Synthesis decision.
5. Ground the sketch in the loaded principles, practices, concepts, architecture records, code style, and testing guidance. State relevant tradeoffs and follow documented repository equivalents when a skill or reference is unavailable.

## Discipline

- Caller's usage first. Write the README-style usage and two or three real call sites before the types, then derive the type sketch from them. The usage is the spec. The two must agree, so reconcile the sketch to the usage, not the reverse.
- Generate exactly one complete whole-shape design. Use matching indexed principles to refine it before writing the Synthesis decision. Record why the shape fits and leave unresolved gaps under `Open questions and risks`.
- Data structures first. Get the core types right and the code becomes obvious. Trace each dominant access pattern through the proposed structure. If the answer is "we'll add a map / index / cache later," the structure is wrong.
- Interface depth. Judge the capability hidden behind the public surface relative to the size of that surface. Prefer a simple interface that pulls complexity into the callee, even when the implementation becomes less simple. Do not put transport or wire types on the public API. Parse into domain types behind the interface.
- Shared state: if two actors might both write, ask "what happens?" If the answer isn't "nothing," default to per-actor state with a merge at the read boundary, guided by matching indexed principles.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO` pseudocode for tricky logic, doc comments stating intent and invariants. A reader should trace data from input to output by reading types and signatures alone.
- Encode invariants in types: hard-to-misuse types > runtime checks > prose comments, guided by matching indexed principles.
- Validate at boundaries, trust types inside, guided by matching indexed principles. Business logic as pure functions. The shell stays thin.
- Single source of truth per invariant. Derive instead of sync.
- Idempotent state transitions where applicable, guided by matching indexed principles. Ask what happens if the operation runs twice or crashes halfway.
- Short call chains. If tracing the flow needs more than three files, flatten the hierarchy using matching indexed principles.
- Place every module where the docs place it. Compare each proposed helper, abstraction or dependency with an existing one, or name the closest and why it doesn't fit.

Produce the best single design you can make. Don't hedge toward a safe-looking middle. The next contributor is an agent that sees only the files it opened and takes the shortest path that compiles; design so a change that looks right from one file is right for the whole repo.

Return the exact package paths and any blocker. Perform no implementation, commit, or user handoff.
