---
name: conventions
description: >-
  Load preferred architectural styles when designing or reviewing component responsibilities, module boundaries, domain models or contracts.
---

# Conventions

Technology-agnostic architectural conventions. Respect explicit project constraints; do not introduce unnecessary layers.

## Load

1. Read this entire file before selection.
2. Select every named convention and each row whose **Load when** matches the task.
3. Resolve paths relative to this skill's installation folder. Read selected files through EOF; do not load unmatched rows.
4. Apply selected conventions. Re-evaluate selection when scope changes.

Report missing or unreadable conventions. Fresh workers load for themselves; reload after context loss.

## Index

| Convention | Load when | File |
|---|---|---|
| Data-behavior separation | assigning domain data and behavior | [references/data-behavior-separation.md](references/data-behavior-separation.md) |
| Behavior composition | combining business operations | [references/behavior-composition.md](references/behavior-composition.md) |
| IDesign method | decomposing responsibilities around volatility | [references/idesign.md](references/idesign.md) |
| Modular architecture | defining module boundaries | [references/modular-architecture.md](references/modular-architecture.md) |
| Contract-first design | defining component interactions | [references/contract-first-design.md](references/contract-first-design.md) |
| Composition over inheritance | designing reusable or interchangeable components | [references/composition-over-inheritance.md](references/composition-over-inheritance.md) |
| External system encapsulation | designing external system access | [references/external-system-encapsulation.md](references/external-system-encapsulation.md) |
| Application orchestration | coordinating use cases or workflows | [references/application-orchestration.md](references/application-orchestration.md) |
| Policy-mechanism separation | separating decisions from execution | [references/policy-mechanism-separation.md](references/policy-mechanism-separation.md) |
| Anti-corruption layer | integrating external systems | [references/anti-corruption-layer.md](references/anti-corruption-layer.md) |
