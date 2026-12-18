---
name: architectural-preferences
description: >-
  Load preferred architectural styles when designing or reviewing component responsibilities, module boundaries, domain models or contracts.
---

# Architectural Preferences

Technology-agnostic architectural preferences. Respect explicit project constraints; do not introduce unnecessary layers.

## Load

1. Read this entire file before selection.
2. Select every named preference and each row whose **Load when** matches the task.
3. Resolve paths relative to this skill's installation folder. Read selected files through EOF; do not load unmatched rows.
4. Apply selected preferences. Re-evaluate selection when scope changes.

Report missing or unreadable preferences. Fresh workers load for themselves; reload after context loss.

## Index

| Preference | Load when | File |
|---|---|---|
| Data-behavior separation | assigning domain data and behavior | [preferences/data-behavior-separation.md](preferences/data-behavior-separation.md) |
| Behavior composition | combining business operations | [preferences/behavior-composition.md](preferences/behavior-composition.md) |
| IDesign method | decomposing responsibilities around volatility | [preferences/idesign.md](preferences/idesign.md) |
| Modular architecture | defining module boundaries | [preferences/modular-architecture.md](preferences/modular-architecture.md) |
| Contract-first design | defining component interactions | [preferences/contract-first-design.md](preferences/contract-first-design.md) |
| Composition over inheritance | designing reusable or interchangeable components | [preferences/composition-over-inheritance.md](preferences/composition-over-inheritance.md) |
| External system encapsulation | designing external system access | [preferences/external-system-encapsulation.md](preferences/external-system-encapsulation.md) |
| Application orchestration | coordinating use cases or workflows | [preferences/application-orchestration.md](preferences/application-orchestration.md) |
| Policy-mechanism separation | separating decisions from execution | [preferences/policy-mechanism-separation.md](preferences/policy-mechanism-separation.md) |
