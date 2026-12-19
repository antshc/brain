---
name: practices
description: >-
  Load preferred architectural styles when designing or reviewing component responsibilities, module boundaries, domain models or contracts.
---

# Practices

Technology-agnostic architectural preferences. Favor selected practices when multiple valid designs exist. Respect explicit project constraints; do not introduce unnecessary layers.

When maintaining this skill, follow [AGENTS.md](AGENTS.md).

## Load

1. Read this entire file before selection.
2. Identify the repository's architectural style: anemic or DDD (rich domain models). If unclear, ask before applying style-specific practices.
3. Select named and matching practices from Common and the chosen style only. Do not mix conflicting styles.
4. Resolve paths relative to this skill's installation folder. Read selected files through EOF; do not load unmatched rows.
5. Apply selected practices. Re-evaluate selection when scope changes.

Report missing or unreadable practices. Fresh workers load for themselves; reload after context loss.

## Index

### Common

| Concept | Load when | File |
|---|---|---|
| Contract-first design | defining component interactions | [common/contract-first-design.md](common/contract-first-design.md) |
| Composition over inheritance | combining business operations or designing reusable components | [common/composition-over-inheritance.md](common/composition-over-inheritance.md) |
| Application orchestration | coordinating use cases or workflows | [common/application-orchestration.md](common/application-orchestration.md) |
| Anti-corruption layer | integrating external systems | [common/anti-corruption-layer.md](common/anti-corruption-layer.md) |
| Resource access encapsulation | designing resource access | [common/resource-access-encapsulation.md](common/resource-access-encapsulation.md) |

### Anemic

| Concept | Load when | File |
|---|---|---|
| Data-behavior separation | assigning domain data and behavior | [anemic/data-behavior-separation.md](anemic/data-behavior-separation.md) |
| IDesign method | decomposing responsibilities around volatility | [anemic/idesign.md](anemic/idesign.md) |
| Modular architecture | defining module boundaries | [anemic/modular-architecture.md](anemic/modular-architecture.md) |
| Policy-mechanism separation | separating decisions from execution | [anemic/policy-mechanism-separation.md](anemic/policy-mechanism-separation.md) |

### DDD

| Concept | Load when | File |
|---|---|---|
| Domain-centric architecture | organizing components | [ddd/domain-centric-architecture.md](ddd/domain-centric-architecture.md) |
| Rich domain models | assigning state and behavior | [ddd/rich-domain-models.md](ddd/rich-domain-models.md) |
| Aggregate boundaries | defining consistency boundaries | [ddd/aggregate-boundaries.md](ddd/aggregate-boundaries.md) |
| Value objects | modeling domain values | [ddd/value-objects.md](ddd/value-objects.md) |
| Semantic typing | defining domain types | [ddd/semantic-typing.md](ddd/semantic-typing.md) |
| Explicit state modeling | modeling lifecycles | [ddd/explicit-state-modeling.md](ddd/explicit-state-modeling.md) |
| Bounded contexts | defining domain boundaries | [ddd/bounded-contexts.md](ddd/bounded-contexts.md) |
| Domain services | assigning cross-object behavior | [ddd/domain-services.md](ddd/domain-services.md) |
| Domain events | communicating domain changes | [ddd/domain-events.md](ddd/domain-events.md) |
| Infrastructure independence | designing infrastructure boundaries | [ddd/infrastructure-independence.md](ddd/infrastructure-independence.md) |
