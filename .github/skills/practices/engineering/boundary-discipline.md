# Boundary discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport, storage, wire and framework types out of the public surface. Business logic has no framework dependencies; use pure functions where the configured architecture permits. The shell that calls it is thin. Keep general-purpose mechanism inside and special-purpose policy at the edge.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it within the configured architecture.

## Anti-corruption layer

Translate external representations into internal domain models.

## Resource access encapsulation

Encapsulate resource access behind meaningful operations and typed models, including filesystem access, external services, storage and internally implemented access mechanisms. Hide queries, transport, serialization and resource-specific mechanics. Keep infrastructure primitives out of consumer contracts and business policy outside adapters.

## Infrastructure independence

Keep domain behavior independent of persistence, transport and frameworks.

## Contract-first design

Define component interaction contracts independently of implementation. For a new or changed boundary, **MUST** specify operations, inputs, outputs, semantics and failure behavior before implementing either side.
