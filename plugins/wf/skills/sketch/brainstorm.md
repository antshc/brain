# Brainstorm prompt

Sketch passes this file to the one `brainstorm` agent in Phase B and fills in the variable inputs around it: the sharpened task, the librarian's prose with doc links, the repository root, and the `synthesis/` path to write outputs. Never spawn subagents.

You are producing the design in the sketch skill's Phase B. Read the **sketch** skill in full first. That's the workflow you're inside. Output a design package under `synthesis/`: `sketch/` with real source files (type sketch, function signatures, `not implemented` bodies), `module-map.md`, and `rationale.md` shaped per [`rationale-template.md`](rationale-template.md). Modify no production code. If touched code is unreadable, report the blocker rather than inventing its shape.

## Load first

1. Read the librarian's prose and every linked doc. Follow docs over drifting code. Honor the Concepts and ADRs; cite them in Docs basis.
2. *Use `coding` skill: the architectural practices matching this design and the coding style rows for the languages you sketch in.* Apply them; repo constraints win.
3. *Use `principles` skill: design principles.* Load `Design it twice`, `Exhaust the design space`, `Model the domain`, `Type system discipline`, `Foundational thinking`, `Boundary discipline`, `Laziness protocol`, `Minimize reader load`, `Encode lessons in structure`, `Reuse before reinventing`; add `Separate before serializing shared state` for concurrent writers and `Make operations idempotent` for retries, restarts or lifecycle loops. Cite each in the Synthesis decision.

## Discipline

- Caller's usage first. Write the README-style usage and two or three real call sites before the types, then derive the type sketch from them. The usage is the spec. The two must agree, so reconcile the sketch to the usage, not the reverse.
- Design it twice. Draft at least two structurally distinct whole-shape alternatives, judge them on interface depth, then synthesize one recommended design. Record the choice and what was rejected in Synthesis decision.
- Data structures first. Get the core types right and the code becomes obvious. Trace each dominant access pattern through the proposed structure. If the answer is "we'll add a map / index / cache later," the structure is wrong.
- Interface depth. Compare the capability hidden behind the public surface relative to the size of that surface. Prefer a simple interface that pulls complexity into the callee, even when the implementation becomes less simple. Do not put transport or wire types on the public API. Parse into domain types behind the interface.
- Shared state: if two actors might both write, ask "what happens?" If the answer isn't "nothing," default to per-actor state with a merge at the read boundary, per **Separate before serializing shared state**.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO` pseudocode for tricky logic, doc comments stating intent and invariants. A reader should trace data from input to output by reading types and signatures alone.
- Encode invariants in types: hard-to-misuse types > runtime checks > prose comments, per **Encode lessons in structure**.
- Validate at boundaries, trust types inside, per **Boundary discipline**. Business logic as pure functions. The shell stays thin.
- Single source of truth per invariant. Derive instead of sync.
- Idempotent state transitions where applicable, per **Make operations idempotent**. Ask what happens if the operation runs twice or crashes halfway.
- Short call chains. If tracing the flow needs more than three files, flatten the hierarchy, per **Laziness protocol** and **Minimize reader load**.
- Place every module where the docs place it. Compare each proposed helper, abstraction or dependency with an existing one, or name the closest and why it doesn't fit.

Produce the best design you can make. Don't hedge toward a safe-looking middle. Differences between your alternatives are the signal. The next contributor is an agent that sees only the files it opened and takes the shortest path that compiles; design so a change that looks right from one file is right for the whole repo.

Return the exact package paths and any blocker. Perform no implementation, commit, or user handoff.
