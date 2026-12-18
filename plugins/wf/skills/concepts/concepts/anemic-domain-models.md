# Anemic Domain Models

Separate domain data from business behavior. Models represent state and relationships; cohesive domain services own business rules, invariants and state transitions. Application services coordinate use cases without absorbing domain logic.

Centralize state-changing rules and ensure all mutation paths preserve invariants. Keep persistence and transport mechanics separate from domain behavior. Choose this approach when separating data representation from behavior improves clarity and composition; rich domain models remain an alternative.
