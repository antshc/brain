# Module design

Screen designs and code sketches for these red flags.

## Shallow module

A large interface hiding little complexity. Judge depth by the capability and policy hidden behind the public surface relative to its size; prefer a simple interface backed by substantial behavior.

A long call chain scatters understanding across layers; one small interface over rich behavior concentrates it.

Signs:

- Callers coordinate several methods to complete one operation.
- Public options expose internal stages or implementation choices.
- Learning the interface does not save the caller from learning the implementation.

## Information leakage

Multiple modules depend on the same internal decision: a representation, policy, or protocol detail appears in more than one place, so a change needs coordinated edits.

Public re-exports of transport or wire types leak. Parse external data into domain types behind the interface; keep storage schemas, framework objects, and protocol details private.

## Temporal decomposition

Modules organized by execution order instead of owned knowledge. Separate load, validate, transform, and save stages often repeat one representation and its invariants across several boundaries.

Group code around domain knowledge and ownership. Methods that run at different times can share a module when they protect the same decisions.

## Pass-through method

A method forwards the same arguments to another method with the same shape, adding a layer without hiding complexity.

Remove it or move responsibility to the module that can complete the operation. Keep a forwarding boundary only when it adds policy, adaptation, a distinct abstraction, or required compatibility.

## Split ownership

More than one module writes the same state or keeps its own copy. An agent editing one writer cannot see the others, so their rules diverge.

Give each piece of state one owner. Other modules read it or ask the owner to change it.

## Two ways to do one task

The design supports more than one way to do the same task. An agent copies whichever it finds first, so every way keeps gaining callers.

Keep one behavioral implementation. Move callers off removable entry points; compatibility entry points may delegate to the canonical implementation.

## Importable internals

A caller can import a module's internals. An agent takes the shortest path that compiles, so internals become part of the interface.

Make internals unreachable from outside the module, so an outside import fails the build.

## Hand-synced list

Two or more places list the same items, and adding an item means editing every list. An agent that sees one list updates only that one.

Keep one list and derive the others from it. If a list cannot be derived, fail the build when the lists disagree.

## Minimize reader load

Reader load is the work a reader must do to understand code. It has two independent axes: layers to trace between the question and the answer, and hidden or mutable state to hold in their head. Guard both.

- Collapse replaceable forwarding layers: wrappers with one caller, adapters with no second implementation, pass-through methods. Inline them.
- Prefer interfaces that hide meaningful decisions. Add a layer or state only when it removes at least as much reader load elsewhere.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

## Composition over inheritance

Compose independent business operations through explicit inputs and outputs. Delegate to cohesive collaborators rather than building rigid inheritance hierarchies.

Favor inheritance for genuine substitutable subtype relationships, required framework extension points, or stable shared lifecycles with controlled extension points (Template Method). Preserve the base contract; do not inherit merely to reuse implementation.

## Policy and mechanism

Separate what should happen from how. Policies own business rules, selection criteria and conditions; mechanisms provide reusable execution. Keep policies free of infrastructure and side effects where possible.
