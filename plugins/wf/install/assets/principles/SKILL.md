---
name: principles
description: >-
  Apply engineering principles, architecture profiles and language-specific conventions. Use when designing, implementing, reviewing, refactoring, debugging or testing software, or when cited. Not for test execution → `testing`; diagnosis procedure → `diagnosing-bugs`.
---

# Principles

Engineering guidance adapted in part from [cursor/plugins pstack](https://github.com/cursor/plugins/tree/main/pstack/skills), including [2f87c854](https://github.com/cursor/plugins/commit/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7), and interface design adapted from mattpocock/skills. Change safety and .NET compatibility draw on Microsoft's [breaking changes](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/dotnet-breaking-changes) and [C# refactoring](https://github.com/dotnet/skills/tree/main/plugins/dotnet/skills/csharp-refactoring).

## Load

Read this index through EOF. Load every named or matching engineering principle and the architecture profile and language conventions matching the affected component and task. When selecting, designing, writing or reviewing unit tests, load the unit testing profile configured for the component that owns the tested behavior. Resolve paths from this installed skill, read selected files through EOF, and reassess on scope, phase or language changes. Named subsections are contextual; do not recursively load them. Do not substitute memory or load unrelated profiles.

Precedence: direct user instructions → repository instructions and Concepts, configured profiles and local conventions → generic principles. **MUST** apply styles to the code a change adds; statements it edits keep their naming and layout. Report missing material guidance and block only dependent decisions. Fresh workers load for themselves.

When a user correction names one instance, **MUST** fix every instance the change added, including same-named members in other projects.

## Components

Configure repository-relative scopes during installation. A component without an architecture profile uses repository conventions; never infer DDD or IDesign from language alone. Language conventions apply to matching files even without a configured architecture. Unconfigured unit testing profiles follow repository conventions.

| Scope | Architecture | Language | Unit testing |
|---|---|---|---|
| Not configured | Repository conventions | Detect from affected files | Repository conventions |

## Unit testing profiles

| Profile | File |
|---|---|
| Solitary | [solitary.md](testing/solitary.md) |
| Sociable | [sociable.md](testing/sociable.md) |

## Engineering index

| Principle | Load when | File |
|---|---|---|
| Module design | modules, interfaces, classes, ownership, or reader load | [module-design.md](engineering/module-design.md) |
| Domain modeling | data shapes, lifecycle, state machines, invariants, or branch-heavy logic | [domain-modeling.md](engineering/domain-modeling.md) |
| Boundary discipline | validation, parsing, contracts, adapters, integrations, persistence, or error boundaries | [boundary-discipline.md](engineering/boundary-discipline.md) |
| Type system discipline | types, signatures, semantic values, variants, nullability, or external data | [type-system-discipline.md](engineering/type-system-discipline.md) |
| Contract evolution | changing, replacing or deprecating an API, model, protocol, schema or consumed contract | [contract-evolution.md](engineering/contract-evolution.md) |
| Change safety | symbol refactoring, generated code, or supported build variants | [change-safety.md](engineering/change-safety.md) |
| Design it twice | material competing interface, seam, state or UX design options | [design-it-twice.md](engineering/design-it-twice.md) |
| Behavioral verification | designing or reviewing tests, verifying outcomes, benchmarking or measuring | [behavioral-verification.md](engineering/behavioral-verification.md) |
| Reuse before reinventing | adding or refactoring capabilities, helpers, models or dependencies | [reuse-before-reinventing.md](engineering/reuse-before-reinventing.md) |
| Fix root causes | diagnosis, regression, error, failing test or repeated failed premise | [fix-root-causes.md](engineering/fix-root-causes.md) |
| Structural guards | recurring correction, enforceable invariant, bulk edits, or rerunnable tooling | [structural-guards.md](engineering/structural-guards.md) |
| State management | concurrent actors, state-changing operations, retries, restarts or cleanup | [state-management.md](engineering/state-management.md) |
| Incremental evolution | implementation, refactoring, multi-step work, migration or design evolution | [incremental-evolution.md](engineering/incremental-evolution.md) |
| Experience first | product, UX, scope or consumer/maintainer experience tradeoffs | [experience-first.md](engineering/experience-first.md) |

## Language index

Load matching style rows for each touched language and the repository's formatter, linter and compiler configuration. For TypeScript/JavaScript use the existing tsconfig, package and lint/formatter configuration.

| Language / profile | Load when | File |
|---|---|---|
| .NET | writing, reviewing or simplifying C# | [code.md](languages/dotnet/code.md) |
| .NET tests | C# tests, fakes or test data | [tests.md](languages/dotnet/tests.md) |
| .NET API contracts | serialized types, REST controllers, facades, API enums or response models | [api-contracts.md](languages/dotnet/api-contracts.md) |
| .NET configuration | adding, reading or changing configuration or result ceilings | [configuration.md](languages/dotnet/configuration.md) |
| .NET binary compatibility | shipped or independently consumed symbols, baselines or friend assemblies | [binary-compatibility.md](languages/dotnet/binary-compatibility.md) |
| .NET IDesign / anemic | configured component, new types or responsibility changes | [architecture.md](languages/dotnet/architecture.md) |
| Python | writing, reviewing or simplifying Python | [code.md](languages/python/code.md) |
| Python DDD | configured component, domain design or business workflows | [ddd.md](languages/python/ddd.md) |

Apply corresponding repository overrides from `overrides/<file name>.md`, if present, after the selected language or architecture guidance.
