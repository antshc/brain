---
name: concepts
description: >-
  Load technology-agnostic architectural concepts from an indexed list when designing component boundaries, responsibilities, dependencies or external system access. Not for project-specific architecture records or engineering principles.
---

# Concepts

Reusable architectural structures and patterns. Select according to the problem; concepts are not mandatory layers.

## Load

1. Read this entire file before selection.
2. Select every named concept and each row whose **Load when** matches the task.
3. Resolve selected paths relative to this skill's installation folder. Read each selected file through EOF. Do not load unmatched rows.
4. Apply selected concepts where relevant. Re-evaluate selection when scope changes.

Report missing or unreadable concepts; do not invent their contents. Fresh workers load for themselves; reload after context loss.

## Index

| Concept | Load when | File |
|---|---|---|
| External system encapsulation | designing access to storage, remote services or messaging | [concepts/external-system-encapsulation.md](concepts/external-system-encapsulation.md) |
| Domain model encapsulation | assigning ownership of domain state, rules or invariants | [concepts/domain-model-encapsulation.md](concepts/domain-model-encapsulation.md) |
| Application orchestration | coordinating use cases, transactions or workflows | [concepts/application-orchestration.md](concepts/application-orchestration.md) |
| Dependency inversion | designing contracts, dependency direction or composition | [concepts/dependency-inversion.md](concepts/dependency-inversion.md) |
| IDesign method | decomposing systems around volatility or assigning manager, engine and accessor roles | [concepts/idesign.md](concepts/idesign.md) |
| Composition over inheritance | designing reusable or interchangeable behaviors | [concepts/composition-over-inheritance.md](concepts/composition-over-inheritance.md) |
| Resilience boundaries | designing failure isolation or unreliable dependencies | [concepts/resilience-boundaries.md](concepts/resilience-boundaries.md) |
| Policy-mechanism separation | separating decision rules from execution mechanics | [concepts/policy-mechanism-separation.md](concepts/policy-mechanism-separation.md) |
| Anemic domain models | separating domain data from business behavior | [concepts/anemic-domain-models.md](concepts/anemic-domain-models.md) |
| Contract-first design | defining component interaction contracts | [concepts/contract-first-design.md](concepts/contract-first-design.md) |
| Modular architecture | decomposing systems into cohesive modules | [concepts/modular-architecture.md](concepts/modular-architecture.md) |
| Anti-corruption layer | integrating systems with different models or semantics | [concepts/anti-corruption-layer.md](concepts/anti-corruption-layer.md) |
