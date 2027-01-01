# .NET architecture

## Layers (IDesign)

Decompose around volatility; introduce a role only where a responsibility warrants it.

- MUST put a new business rule in an `*Engine`.
- MUST keep a `*Manager` to orchestrating the use case.
- MUST reach a repository or other resource from a Manager through an `*Accessor`.

## Application orchestration and policy

Managers coordinate use-case ordering, transaction boundaries and progress; Engines own business decisions; Accessors own resource interactions.

## Policy and mechanism

Separate what should happen from how. Policies own business rules, selection criteria and conditions; mechanisms provide reusable execution. Keep policies free of infrastructure and side effects where possible.

## Data and behavior

Models hold state; services own behavior and state transitions. A model may expose methods over its own data (derived values, copies, simple marks). Prefer immutable models; allow setters on a record that a service fills across the steps of one operation.

## Modules

Cohesive modules with explicit public contracts and private implementations; communicate only through the contracts.
