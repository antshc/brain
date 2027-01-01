# Python DDD

Favor these practices where the configured component uses DDD; use matching sections rather than introducing unnecessary patterns.

## Domain-centric architecture

Organize components around domain capabilities rather than technical layers.

## Rich domain models

Encapsulate state, behavior and invariants within domain objects. Expose meaningful operations rather than unrestricted mutations.

## Aggregate boundaries

Control mutations through aggregate roots. Keep invariants within aggregate boundaries and coordinate cross-aggregate changes explicitly.

## Value objects

Represent domain concepts using immutable, validated types with value equality.

## Bounded contexts

Isolate domain models, terminology and responsibilities across business boundaries.

## Domain services

Encapsulate business operations that do not naturally belong to an entity or value object.

## Domain events

Represent meaningful domain changes as explicit, typed events.

## Application orchestration

Separate use-case coordination from business logic and infrastructure. Application services coordinate operation ordering, transaction boundaries and workflow progress. Delegate decisions to domain behavior and resource access to dedicated collaborators.
