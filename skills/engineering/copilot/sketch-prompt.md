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

Apply the repository's configured architecture and language conventions. Repository constraints win. Apply **Module design**, **Domain modeling**, **Type system discipline**, **Boundary discipline**, **Incremental evolution**, **Structural guards**, and **Reuse before reinventing**. Apply **State management** for concurrency, retries and lifecycle operations.

Ground choices in repository conventions and linked evidence. Cite material
principles and tradeoffs in Synthesis. Reassess when the task,
design seam, concurrency model, or language changes.

Never substitute memory or summaries. Missing repository instruction or
reference → use
repository instructions and documented equivalents; otherwise record the gap
and affected design claim.

## Discipline

- Caller's usage first. Write the README-style usage and two or three real call
  sites before the types, then derive the type sketch from them. The usage is
  the spec. The two must agree, so reconcile the sketch to the usage, not the
  reverse.
- Generate exactly one complete whole-shape design. Apply **Module design** to refine it before writing the
  Synthesis decision. Record why the shape fits and leave unresolved gaps under
  `Open questions and risks`.
- Data structures first, per **Domain modeling**. Get the core types
  right and the code becomes obvious. Trace each dominant access pattern
  through the proposed structure. If the answer is "we'll add a map / index /
  cache later," the structure is wrong.
- Interface depth. Judge the capability hidden behind the public surface
  relative to the size of that surface. Prefer a simple interface that pulls
  complexity into the callee, even when the implementation becomes less simple,
  per **Module design**. Do not put transport or wire types on the
  public API. Parse into domain types behind the interface, per
  **Boundary discipline**.
- Shared state: if two actors might both write, ask "what happens?" If the
  answer isn't "nothing," default to per-actor state with a merge at the read
  boundary, per **State management**.
- Make boundaries visible. `not implemented` errors for bodies, `// TODO`
  pseudocode for tricky logic, doc comments stating intent and invariants. A
  reader should trace data from input to output by reading types and signatures
  alone.
- Encode invariants in domain models: hard-to-misuse types > runtime checks >
  prose comments, per **Domain modeling**, **Type system discipline**, and
  **Structural guards**.
- Define contracts before implementation, per **Boundary discipline**. Include
  operations, typed inputs and outputs, semantics, and failure behavior.
- Validate at boundaries, trust types inside, per **Boundary discipline**. Keep business behavior infrastructure-independent and the shell thin.
- Own infrastructure behind operations and typed models, per **Boundary discipline**.
- Compose cohesive collaborators; add inheritance only for a real substitution
  contract, per **Module design**.
- Keep one source of truth per invariant. Derive instead of sync.
- Make state transitions idempotent where applicable, per **State management**. Ask what happens if the operation runs twice or crashes halfway.
- Short call chains. If tracing the flow needs more than three files, flatten
  the hierarchy, per **Module design**.
- Place every module where the docs place it. Compare each proposed helper,
  abstraction, or dependency with an existing one, per **Reuse before
  reinventing**; name the closest and why it does not fit.

Produce the best single design you can make. Don't hedge toward a safe-looking
middle. The next contributor sees only the files it opened and takes the
shortest path that compiles; design so a change that looks right from one file
is right for the whole repo.

## Output

Return the exact package paths and any blocker. Perform no implementation,
commit, or user handoff.
