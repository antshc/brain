# Domain Model Encapsulation

Place business rules, invariants and state transitions with the domain objects that own them. Expose meaningful operations rather than unrestricted state mutation. Entities own identity and lifecycle; value objects represent meaningful values; aggregates define consistency boundaries.

Keep persistence and transport mechanics outside the domain model. Use domain services for behavior that has no natural entity or value object owner. Introduce these structures where domain complexity warrants them.
