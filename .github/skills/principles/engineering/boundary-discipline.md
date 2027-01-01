# Boundary discipline

Validate, parse and narrow external data once at system boundaries. Translate external representations into internal typed models (anti-corruption layer). Trust established invariants inside; avoid repeating validation.

Encapsulate storage, filesystem, transport, serialization and external services behind meaningful resource operations. Keep infrastructure primitives out of consumer contracts and business policy outside adapters. Separate policy from mechanism; keep business behavior infrastructure-independent, using pure functions where useful. Keep framework shells thin.

Define operations, inputs, outputs, semantics and failure behavior before implementing either side of a new or changed boundary. Do not prescribe unnecessary layers.
