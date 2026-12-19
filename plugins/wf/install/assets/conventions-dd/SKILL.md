---
name: conventions-dd
description: >-
  Load DDD and strong typing conventions when designing or reviewing domain models, aggregates, bounded contexts or component contracts.
---

# DDD Conventions

Technology-agnostic DDD conventions favoring rich domain models and strong typing. Use as an alternative to anemic-model conventions. Respect explicit project constraints; do not introduce unnecessary layers.

## Load

1. Read this entire file before selection.
2. Select every named convention and each row whose **Load when** matches the task.
3. Resolve paths relative to this skill's installation folder. Read selected files through EOF; do not load unmatched rows.
4. Apply selected conventions. Re-evaluate selection when scope changes.

Report missing or unreadable conventions. Fresh workers load for themselves; reload after context loss.

## Index

| Convention | Load when | File |
|---|---|---|
| Domain-centric architecture | organizing components | [references/domain-centric-architecture.md](references/domain-centric-architecture.md) |
| Rich domain models | assigning state and behavior | [references/rich-domain-models.md](references/rich-domain-models.md) |
| Aggregate boundaries | defining consistency boundaries | [references/aggregate-boundaries.md](references/aggregate-boundaries.md) |
| Value objects | modeling domain values | [references/value-objects.md](references/value-objects.md) |
| Semantic typing | defining domain types | [references/semantic-typing.md](references/semantic-typing.md) |
| Explicit state modeling | modeling lifecycles | [references/explicit-state-modeling.md](references/explicit-state-modeling.md) |
| Bounded contexts | defining domain boundaries | [references/bounded-contexts.md](references/bounded-contexts.md) |
| Domain services | assigning cross-object behavior | [references/domain-services.md](references/domain-services.md) |
| Domain events | communicating domain changes | [references/domain-events.md](references/domain-events.md) |
| Infrastructure independence | designing infrastructure boundaries | [references/infrastructure-independence.md](references/infrastructure-independence.md) |
| Anti-corruption layer | integrating external systems | [references/anti-corruption-layer.md](references/anti-corruption-layer.md) |
| Application orchestration | coordinating use cases | [references/application-orchestration.md](references/application-orchestration.md) |
| Contract-first design | defining component interactions | [references/contract-first-design.md](references/contract-first-design.md) |
| Composition over inheritance | designing reusable behavior | [references/composition-over-inheritance.md](references/composition-over-inheritance.md) |
