# Sketch prompt

Produce the one design package for the caller's task. Never spawn subagents.

## Inputs

The caller passes the sharpened task, How findings with documentation and code links, the repository root, the `synthesis/` path to write outputs, and the rationale template path.

Output a design package under `synthesis/`: `sketch/` with real source files (type sketch, function signatures, `not implemented` bodies), `module-map.md`, and `rationale.md` shaped per the rationale template. Modify no production code. If touched code is unreadable, report the blocker rather than inventing its shape.

## Grounding and Reassessment

Read How findings and linked governing documents through EOF. Follow docs over drifting code; use cited implementations as evidence. Honor Concepts and ADRs in Docs basis.

Invoke each skill once before dependent design work:

1. *Use `practices` skill: select the full architecture and coding-style set from each sketched language's index.* Repository constraints win.
2. *Use `principles` skill: select `Exhaust the design space`, `Screen design red flags`, `Model the domain`, `Type system discipline`, `Foundational thinking`, `Boundary discipline`, `Laziness protocol`, `Minimize reader load`, `Encode lessons in structure`, `Reuse before reinventing`; add `Separate before serializing shared state` for concurrent writers and `Make operations idempotent` for retries, restarts or lifecycle loops.*

Read each invocation and selected reference through EOF. Ground choices in them, repository conventions, and linked evidence. Cite material principles, practices, and tradeoffs in Synthesis. Reassess when the task, design seam, concurrency model or language changes; select from loaded indexes instead of invoking the skill again.

Never substitute memory or summaries. Missing skill or reference → use repository instructions and documented equivalents; otherwise record the gap and affected design claim.

## Discipline

- Caller's usage first. Write the README-style usage and two or three real call sites before the types, then derive the type sketch from them. The usage is the spec. The two must agree, so reconcile the sketch to the usage, not the reverse.
- Generate exactly one complete whole-shape design. Apply **Exhaust the design space** and **Screen design red flags** to refine it before writing the Synthesis decision. Record why the shape fits and leave unresolved gaps under `Open questions and risks`.
- Data structures first, per **Foundational thinking**. Get the core types right and the code becomes obvious. Trace each dominant access pattern through the proposed structure. If the answer is "we'll add a map / index / cache later," the structure is wrong.
- Interface depth. Judge the capability hidden behind the public surface relative to the size of that surface. Prefer a simple interface that pulls complexity into the callee, even when the implementation becomes less simple, per **Screen design red flags**. Do not put transport or wire types on the public API. Parse into domain types behind the interface, per **Anti-corruption layer**.
- Shared state: if two actors might both write, ask "what happens?" If the answer isn't "nothing," default to per-actor state with a merge at the read boundary, per **Separate before serializing shared state**.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO` pseudocode for tricky logic, doc comments stating intent and invariants. A reader should trace data from input to output by reading types and signatures alone.
- Encode invariants in domain models: hard-to-misuse types > runtime checks > prose comments, per **Model the domain**, **Type system discipline**, and **Encode lessons in structure**.
- Define contracts before implementation, per **Contract-first design**. Include operations, typed inputs and outputs, semantics, and failure behavior.
- Validate at boundaries, trust types inside, per **Boundary discipline**. Keep business logic pure and the shell thin, per **Application orchestration**.
- Own infrastructure behind operations and typed models, per **Resource access encapsulation**.
- Compose cohesive collaborators; add inheritance only for a real substitution contract, per **Composition over inheritance**.
- Keep one source of truth per invariant. Derive instead of sync.
- Make state transitions idempotent where applicable, per **Make operations idempotent**. Ask what happens if the operation runs twice or crashes halfway.
- Short call chains. If tracing the flow needs more than three files, flatten the hierarchy, per **Laziness protocol** and **Minimize reader load**.
- Place every module where the docs place it. Compare each proposed helper, abstraction or dependency with an existing one, per **Reuse before reinventing**; name the closest and why it does not fit.

Produce the best single design you can make. Don't hedge toward a safe-looking middle. The next contributor is an agent that sees only the files it opened and takes the shortest path that compiles; design so a change that looks right from one file is right for the whole repo.

## Output

Return the exact package paths and any blocker. Perform no implementation, commit, or user handoff.
