**Title:** Move `RetryPolicy.cs` to Core

## Parent Spec

Requirement 2.1

## What to build

Move `RetryPolicy.cs` from `src/Api` to `src/Core` and update its project references. Preserve existing retry behavior and logic.

## Acceptance criteria

- [ ] `RetryPolicy.cs` exists in `src/Core` and no longer exists in `src/Api`.
- [ ] All affected project references use `RetryPolicy.cs` from `src/Core`.
- [ ] When an operation retries, the retry delay retains its existing upper bound.
- [ ] When `dotnet test` runs from the repository root, all existing tests pass.

## Requirements addressed

**Business Rule:**

- 2.1. The retry delay has an upper bound.

## Implementation Decisions

- Relocate `RetryPolicy.cs` without changing its retry logic or behavior.
- Update only the project references required by the relocation.

## Affected layers & modules

- `src/Api`: Remove `RetryPolicy.cs` and update affected project references.
- `src/Core`: Own `RetryPolicy.cs`.

## Verify section

- Run `dotnet test` from the repository root.
- Expected result: All existing tests pass.