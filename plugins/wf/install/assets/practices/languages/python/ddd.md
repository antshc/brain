# Domain-driven design

Favor DDD when multiple valid designs exist. Explicit project constraints win.

- Package by domain capability, not layer.
- Bounded contexts, each with its own ubiquitous language.
- Rich, not anemic, domain model.
- Aggregate roots guard invariants; explicit cross-aggregate coordination.
- Immutable, self-validating value objects.
- Domain services only for ownerless business behavior.
- Typed domain events.
- Thin application services: orchestration and transactions; no business decisions or direct resource access.
