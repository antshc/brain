# Incremental evolution

## Scope and simplification

Make the smallest correct change. Consolidate duplicated decisions; remove complexity introduced or made obsolete by the change before adding more. Leave unrelated dead code alone and report it. No speculative helpers, guards, features or dependencies. Preserve existing naming, formatting, test setup and behavior unless the task requires a change. Use guard clauses to avoid unnecessary wrapping. Separate prerequisite refactoring from behavior changes when committing.

## Design evolution

When a requirement exposes a structural mismatch, reconsider the affected design as if the requirement had been foundational. Read affected code and propagate the new contract through callers, tests and docs. Do not bolt on parallel paths or broaden scope without necessity. Prefer small increments that deepen coherent abstractions.

## Verifiable sequence

Scaffold shared prerequisites first, after needed removals. Sequence work into small checkable units: establish baseline, make one change, verify, then proceed. Separate structural and behavioral changes; prefer a failing behavior test before its fix. During an explicitly bounded rewrite or migration, planned, scoped, reversible intermediate breakage is acceptable inside a phase; require verification at each declared boundary and full static and runtime checks at completion.
